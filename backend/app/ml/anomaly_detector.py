from pathlib import Path
from typing import Dict, List, Any
import math
import numpy as np
import joblib
from sklearn.ensemble import IsolationForest
from app.config import MODELS_DIR
from app.ml.feature_engineering import extract_session_features

MODEL_PATH = MODELS_DIR / "isolation_forest.joblib"

class IsolationForestBaseline:
    def __init__(self, contamination: float = 0.05, random_state: int = 42):
        self.contamination = contamination
        self.random_state = random_state
        self.model: IsolationForest | None = None
        self.is_fitted = False
        self.load_or_initialize()

    def load_or_initialize(self):
        """Loads saved model if exists, otherwise initializes a new instance."""
        if MODEL_PATH.exists():
            try:
                self.model = joblib.load(MODEL_PATH)
                self.is_fitted = True
            except Exception as e:
                print(f"[AnomalyDetector] Warning loading model: {e}")
                self.model = IsolationForest(contamination=self.contamination, random_state=self.random_state)
                self.is_fitted = False
        else:
            self.model = IsolationForest(contamination=self.contamination, random_state=self.random_state)
            self.is_fitted = False

    def fit(self, training_sessions_features: np.ndarray):
        """Fits Isolation Forest on baseline session vectors and saves to disk."""
        if len(training_sessions_features) < 5:
            # Generate synthetic perturbations if sparse
            jitter = np.random.normal(0, 0.02, (30, training_sessions_features.shape[1]))
            repeated = np.tile(training_sessions_features, (math.ceil(30 / len(training_sessions_features)), 1))[:30]
            training_sessions_features = np.clip(repeated + jitter, 0.0, 1.0)

        self.model.fit(training_sessions_features)
        self.is_fitted = True
        joblib.dump(self.model, MODEL_PATH)

    def score_session(self, events: List[Dict[str, Any]], user_start="09:00", user_end="18:00") -> Dict[str, Any]:
        """
        Computes Isolation Forest anomaly score for a session.
        Returns:
            - raw_score: float (decision_function output)
            - normalized_score: float [0, 100] (0 = totally normal, 100 = critical anomaly)
            - is_anomaly: bool
        """
        if not events:
            return {"raw_score": 0.0, "normalized_score": 0.0, "is_anomaly": False}

        feat = extract_session_features(events, user_start, user_end).reshape(1, -1)

        if not self.is_fitted:
            # Fallback bootstrap fitting with normal synthetic vector
            dummy_normal = np.random.uniform(0.05, 0.25, (25, 12))
            self.model.fit(dummy_normal)
            self.is_fitted = True

        raw_score = float(self.model.decision_function(feat)[0])
        prediction = int(self.model.predict(feat)[0])  # +1 for normal, -1 for anomaly

        # Decision function: higher values mean normal (~ +0.2), lower mean anomaly (~ -0.3)
        # Normalize into 0-100:
        # score >= 0.2 -> 5, score = 0.0 -> 50, score <= -0.2 -> 95
        normalized = np.clip(50.0 - (raw_score * 180.0), 0.0, 100.0)

        return {
            "raw_score": round(raw_score, 4),
            "normalized_score": round(float(normalized), 1),
            "is_anomaly": prediction == -1
        }

# Global singleton
baseline_detector = IsolationForestBaseline()
