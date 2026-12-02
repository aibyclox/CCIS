from typing import Dict, List, Any
import numpy as np
from app.config import settings
from app.ml.preprocessing import assess_resource_sensitivity

class RiskEngine:
    def __init__(self):
        self.weights = {
            "anomaly": settings.WEIGHT_ANOMALY_SCORE,
            "sequence": settings.WEIGHT_SEQUENCE_SCORE,
            "contradiction": settings.WEIGHT_CONTRADICTION_SCORE,
            "resource": settings.WEIGHT_RESOURCE_SENSITIVITY,
            "context": settings.WEIGHT_CONTEXT_CONFIDENCE
        }

    def calculate_overall_risk(
        self,
        anomaly_score: float,
        sequence_score: float,
        contradiction_score: float,
        events: List[Dict[str, Any]],
        top_hypothesis: str,
        hypothesis_confidence: float
    ) -> Dict[str, Any]:
        """
        Synthesizes anomaly scores, sequence surprise, contradiction deviations,
        and resource sensitivity into a composite explainable risk metric [0, 100].
        """
        # Resource sensitivity contribution (max sensitivity across events scaled to 100)
        max_res_sens = max([assess_resource_sensitivity(e.get("resource", "")) for e in events]) if events else 0.1
        resource_score = max_res_sens * 100.0

        # Context/hypothesis contribution:
        # If hypothesis is "Compromised authenticated session", higher risk modifier
        if "Compromised" in top_hypothesis:
            context_score = 80.0 + hypothesis_confidence * 20.0
        elif "Insider" in top_hypothesis:
            context_score = 65.0 + hypothesis_confidence * 15.0
        elif "Automated" in top_hypothesis:
            context_score = 45.0
        else:
            context_score = 15.0

        contrib_anomaly = anomaly_score * self.weights["anomaly"]
        contrib_sequence = sequence_score * self.weights["sequence"]
        contrib_contradiction = contradiction_score * self.weights["contradiction"]
        contrib_resource = resource_score * self.weights["resource"]
        contrib_context = context_score * self.weights["context"]

        raw_total = contrib_anomaly + contrib_sequence + contrib_contradiction + contrib_resource + contrib_context
        final_risk = round(float(np.clip(raw_total, 0.0, 100.0)), 1)

        # Categorize
        if final_risk <= 30.0:
            risk_level = "LOW"
            color = "#10B981" # Emerald Green
        elif final_risk <= 60.0:
            risk_level = "MEDIUM"
            color = "#F59E0B" # Amber
        elif final_risk <= 80.0:
            risk_level = "HIGH"
            color = "#F97316" # Orange
        else:
            risk_level = "CRITICAL"
            color = "#EF4444" # Red

        factor_breakdown = {
            "anomaly_detector_contribution": round(contrib_anomaly, 1),
            "sequence_model_contribution": round(contrib_sequence, 1),
            "contradiction_engine_contribution": round(contrib_contradiction, 1),
            "resource_sensitivity_contribution": round(contrib_resource, 1),
            "context_hypothesis_contribution": round(contrib_context, 1)
        }

        return {
            "risk_score": final_risk,
            "risk_level": risk_level,
            "color": color,
            "factor_breakdown": factor_breakdown,
            "weights": self.weights
        }

# Global singleton
risk_engine = RiskEngine()

