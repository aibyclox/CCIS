from typing import List, Dict, Any
import numpy as np

HYPOTHESIS_NAMES = [
    "Legitimate unusual activity",
    "Compromised authenticated session",
    "Automated/system process",
    "Insider-like anomalous behavior"
]

class AttackHypothesisEngine:
    """
    Evaluates evidence vectors across session attributes to generate
    calibrated probabilities for competing operational hypotheses.
    """

    def evaluate_hypotheses(
        self,
        deviations: Dict[str, float],
        contradiction_score: float,
        events: List[Dict[str, Any]],
        authentication_status: str = "VALID"
    ) -> Dict[str, Any]:
        """
        Calculates normalized probabilities [%] for competing hypotheses.
        """
        # Feature extraction
        max_priv = max([int(e.get("privilege_level", 1)) for e in events]) if events else 1
        has_external_proxy = any("PROXY" in str(e.get("location_category", "")).upper() for e in events)
        has_credential_access = any("CREDENTIAL" in str(e.get("application", "")).upper() or "VAULT" in str(e.get("resource", "")).upper() for e in events)
        has_bulk_export = any("EXPORT" in str(e.get("action", "")).upper() or float(e.get("data_volume", 0)) > 200.0 for e in events)
        
        # Velocity in seconds
        timestamps = [e.get("timestamp") for e in events if e.get("timestamp")]
        rapid_automated = False
        if len(timestamps) >= 4:
            total_sec = (timestamps[-1] - timestamps[0]).total_seconds()
            if total_sec > 0 and (total_sec / len(timestamps)) < 2.0:
                rapid_automated = True

        # Unnormalized likelihood scores
        scores = {}

        # 1. Compromised Authenticated Session
        # Strongly signaled by: external proxy, credential dump, privilege elevation, high contradiction
        comp_signal = (
            (contradiction_score / 100.0) * 4.0 +
            (1.5 if has_external_proxy else 0.0) +
            (2.0 if has_credential_access else 0.0) +
            (1.5 if has_bulk_export else 0.0) +
            (1.0 if max_priv >= 3 else 0.0)
        )
        scores["Compromised authenticated session"] = max(0.05, comp_signal)

        # 2. Legitimate unusual activity
        # High when contradiction is moderate, internal office location, no proxy, no credential theft
        legit_signal = (
            max(0.1, (100.0 - contradiction_score) / 100.0 * 5.0) +
            (1.5 if not has_external_proxy else -2.0) +
            (1.0 if not has_credential_access else -3.0) +
            (1.0 if not has_bulk_export else -2.5)
        )
        scores["Legitimate unusual activity"] = max(0.02, legit_signal)

        # 3. Automated / System process
        # High when event velocity is machine-like, repetitive actions
        auto_signal = (
            (2.5 if rapid_automated else 0.2) +
            (1.0 if deviations.get("temporal", 0.0) > 40.0 else 0.2) +
            (0.5 if not has_credential_access else 0.1)
        )
        scores["Automated/system process"] = max(0.02, auto_signal)

        # 4. Insider-like anomalous behavior
        # Internal network location, but accessing unauthorized sensitive resources or unusual bulk data
        insider_signal = (
            (1.5 if not has_external_proxy else 0.2) +
            (2.0 if has_bulk_export else 0.2) +
            (1.5 if deviations.get("privilege", 0.0) > 50.0 else 0.2) +
            (1.0 if deviations.get("resource", 0.0) > 60.0 else 0.1)
        )
        scores["Insider-like anomalous behavior"] = max(0.02, insider_signal)

        # Softmax / Normalization to 100%
        exp_scores = {k: np.exp(v) for k, v in scores.items()}
        total_exp = sum(exp_scores.values())
        probabilities = {k: round(float((v / total_exp) * 100.0), 1) for k, v in exp_scores.items()}

        # Top hypothesis
        top_hypo = max(probabilities.items(), key=lambda item: item[1])

        return {
            "probabilities": probabilities,
            "top_hypothesis": top_hypo[0],
            "confidence": round(top_hypo[1] / 100.0, 2),
            "disclaimer": "Simulated probabilistic model estimate for defensive triage; not an authoritative forensic determination."
        }

# Global singleton
hypothesis_engine = AttackHypothesisEngine()

