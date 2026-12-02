from pathlib import Path
from typing import List, Dict, Any, Tuple
import torch
import torch.nn as nn
import numpy as np
from app.config import MODELS_DIR
from app.ml.preprocessing import KNOWN_APPLICATIONS, KNOWN_ACTIONS

MODEL_WEIGHTS_PATH = MODELS_DIR / "lstm_sequence.pt"

class SequenceLSTM(nn.Module):
    """
    Recurrent LSTM model for action-application sequence encoding
    and sequence transition anomaly scoring.
    """
    def __init__(self, vocab_size: int, embed_dim: int = 32, hidden_dim: int = 64):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embed_dim)
        self.lstm = nn.LSTM(embed_dim, hidden_dim, batch_first=True, num_layers=2)
        self.fc = nn.Linear(hidden_dim, vocab_size)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        embedded = self.embedding(x)
        out, _ = self.lstm(embedded)
        logits = self.fc(out)
        return logits


class TemporalSequenceModel:
    def __init__(self):
        # Build vocabulary
        self.vocab = {"<PAD>": 0, "<UNK>": 1}
        for act in KNOWN_ACTIONS:
            self.vocab[f"ACT:{act}"] = len(self.vocab)
        for app in KNOWN_APPLICATIONS:
            self.vocab[f"APP:{app}"] = len(self.vocab)

        self.vocab_size = len(self.vocab)
        self.model = SequenceLSTM(vocab_size=self.vocab_size, embed_dim=32, hidden_dim=64)
        self.device = torch.device("cpu")
        self.model.to(self.device)
        self.is_trained = False
        self.load_or_train_baseline()

    def tokenize_event(self, event: Dict[str, Any]) -> int:
        act = event.get("action", "")
        app = event.get("application", "")

        if act in ("LOGIN", "LOGOUT"):
            key = f"ACT:{act}"
        else:
            key = f"APP:{app}"
            if key not in self.vocab:
                key = f"ACT:{act}"

        return self.vocab.get(key, self.vocab["<UNK>"])

    def sequence_to_tensor(self, events: List[Dict[str, Any]]) -> torch.Tensor:
        tokens = [self.tokenize_event(e) for e in events]
        if not tokens:
            tokens = [self.vocab["<PAD>"]]
        return torch.tensor([tokens], dtype=torch.long, device=self.device)

    def load_or_train_baseline(self):
        """Pre-trains LSTM on canonical sequence paths across all user profiles."""
        self.train_on_canonical_data()

    def train_on_canonical_data(self):
        from app.simulation.normal_behavior import USER_ARCHETYPES
        
        training_sequences = []
        for arch in USER_ARCHETYPES.values():
            for seq in arch["canonical_sequences"]:
                tokens = []
                for s in seq:
                    if s in ("LOGIN", "LOGOUT"):
                        tokens.append(self.vocab.get(f"ACT:{s}", self.vocab["<UNK>"]))
                    else:
                        tokens.append(self.vocab.get(f"APP:{s}", self.vocab.get(f"ACT:{s}", self.vocab["<UNK>"])))
                # Augment with repetitions
                for _ in range(5):
                    training_sequences.append(tokens)

        # Pad sequences to max length
        max_len = max(len(s) for s in training_sequences)
        padded = []
        for s in training_sequences:
            pad = s + [self.vocab["<PAD>"]] * (max_len - len(s))
            padded.append(pad)

        x_data = torch.tensor(padded, dtype=torch.long, device=self.device)
        optimizer = torch.optim.Adam(self.model.parameters(), lr=0.015)
        criterion = nn.CrossEntropyLoss(ignore_index=self.vocab["<PAD>"])

        self.model.train()
        for epoch in range(80):
            optimizer.zero_grad()
            logits = self.model(x_data[:, :-1])
            targets = x_data[:, 1:]
            loss = criterion(logits.reshape(-1, self.vocab_size), targets.reshape(-1))
            loss.backward()
            optimizer.step()

        self.model.eval()
        self.is_trained = True
        torch.save(self.model.state_dict(), MODEL_WEIGHTS_PATH)

    def score_sequence(self, events: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Computes the sequence surprise/anomaly score.
        Returns:
            - sequence_score: float (0.0 to 100.0)
            - transitions: list of {from, to, surprise_score}
            - is_anomalous: bool
        """
        if not events or len(events) < 2:
            return {
                "sequence_score": 5.0,
                "transitions": [],
                "is_anomalous": False
            }

        self.model.eval()
        x = self.sequence_to_tensor(events)
        
        with torch.no_grad():
            logits = self.model(x[:, :-1]) # [1, seq_len-1, vocab_size]
            targets = x[:, 1:]             # [1, seq_len-1]
            
            criterion = nn.CrossEntropyLoss(reduction="none", ignore_index=self.vocab["<PAD>"])
            losses = criterion(logits.reshape(-1, self.vocab_size), targets.reshape(-1)).cpu().numpy()

        transitions = []
        for i in range(len(events) - 1):
            src = events[i].get("application") if events[i].get("action") not in ("LOGIN", "LOGOUT") else events[i].get("action")
            dst = events[i+1].get("application") if events[i+1].get("action") not in ("LOGIN", "LOGOUT") else events[i+1].get("action")
            loss_val = float(losses[i]) if i < len(losses) else 0.0
            surprise_pct = min(100.0, loss_val * 16.0)
            transitions.append({
                "from": src,
                "to": dst,
                "surprise_score": round(surprise_pct, 1)
            })

        avg_loss = float(np.mean(losses)) if len(losses) > 0 else 0.0
        # Normal sequences average loss ~ 0.1 - 0.7 -> score 3 - 22
        # Suspicious sequences loss ~ 3.5 - 6.0 -> score 75 - 100
        sequence_score = np.clip(avg_loss * 16.0, 0.0, 100.0)

        return {
            "sequence_score": round(float(sequence_score), 1),
            "transitions": transitions,
            "is_anomalous": sequence_score > 60.0
        }

# Global singleton
sequence_model = TemporalSequenceModel()
