from typing import List, Dict, Any, Tuple
import numpy as np
from app.config import settings
from app.ml.preprocessing import assess_resource_sensitivity, compute_temporal_deviation
from app.ml.sequence_model import sequence_model

class BehavioralContradictionEngine:
    def __init__(self):
        self.weights = {
            "app": settings.WEIGHT_APP_DEV,
            "resource": settings.WEIGHT_RESOURCE_DEV,
            "action": settings.WEIGHT_ACTION_DEV,
            "sequence": settings.WEIGHT_SEQUENCE_DEV,
            "temporal": settings.WEIGHT_TEMPORAL_DEV,
            "privilege": settings.WEIGHT_PRIVILEGE_DEV,
            "context": settings.WEIGHT_CONTEXT_DEV
        }

    def compute_deviations(
        self,
        events: List[Dict[str, Any]],
        profile_data: Dict[str, Any],
        user_archetype: Dict[str, Any]
    ) -> Dict[str, float]:
        """
        Calculates all 7 behavioral deviations [0.0 - 100.0] against the user's Behavioral DNA.
        """
        if not events:
            return {k: 0.0 for k in self.weights.keys()}

        common_apps = profile_data.get("common_applications", {}) or {}
        common_res = profile_data.get("common_resources", {}) or {}
        common_acts = profile_data.get("common_actions", {}) or {}
        
        # 1. Application Deviation
        app_penalties = []
        for e in events:
            app = e.get("application", "")
            if app in common_apps:
                freq = common_apps[app]
                # High frequency -> low penalty, low frequency -> small penalty
                app_penalties.append(max(0.0, (1.0 - freq * 2.0) * 20.0))
            else:
                # Completely unknown application for this user
                app_penalties.append(95.0)
        app_dev = float(np.mean(app_penalties))

        # 2. Resource Deviation
        res_penalties = []
        for e in events:
            res = e.get("resource", "")
            sens = assess_resource_sensitivity(res)
            if res in common_res:
                res_penalties.append(5.0)
            else:
                # Unknown resource scaled by its inherent sensitivity
                res_penalties.append(min(100.0, 45.0 + sens * 55.0))
        resource_dev = float(np.mean(res_penalties))

        # 3. Action Deviation
        act_penalties = []
        for e in events:
            act = e.get("action", "")
            if act in common_acts:
                act_penalties.append(max(0.0, (1.0 - common_acts[act]) * 20.0))
            else:
                act_penalties.append(90.0)
        action_dev = float(np.mean(act_penalties))

        # 4. Sequence Deviation (from LSTM model)
        seq_res = sequence_model.score_sequence(events)
        sequence_dev = float(seq_res["sequence_score"])

        # 5. Temporal Deviation (Time of day / Day of week)
        start_time_str = user_archetype.get("typical_login_start", "09:00")
        end_time_str = user_archetype.get("typical_login_end", "18:00")
        temp_scores = [compute_temporal_deviation(e.get("timestamp"), start_time_str, end_time_str) for e in events]
        temporal_dev = float(np.mean(temp_scores)) if temp_scores else 0.0

        # 6. Privilege Deviation
        allowed_priv = user_archetype.get("allowed_privilege", 1)
        priv_scores = []
        for e in events:
            priv = int(e.get("privilege_level", 1))
            if priv <= allowed_priv:
                priv_scores.append(0.0)
            elif priv == allowed_priv + 1:
                priv_scores.append(55.0)  # Elevated jump
            else:
                priv_scores.append(98.0)  # Immediate admin/root jump
        privilege_dev = float(np.max(priv_scores)) if priv_scores else 0.0

        # 7. Context Deviation (Device, Network Location, Velocity)
        known_device = user_archetype.get("device", "")
        primary_loc = user_archetype.get("primary_location", "OFFICE_INTERNAL")
        ctx_scores = []
        for e in events:
            dev_score = 0.0 if e.get("device") == known_device else 50.0
            loc = e.get("location_category", "")
            loc_score = 0.0 if loc == primary_loc else (90.0 if "PROXY" in loc or "EXTERNAL" in loc else 30.0)
            ctx_scores.append(dev_score * 0.4 + loc_score * 0.6)
        context_dev = float(np.mean(ctx_scores)) if ctx_scores else 0.0

        return {
            "app": round(app_dev, 1),
            "resource": round(resource_dev, 1),
            "action": round(action_dev, 1),
            "sequence": round(sequence_dev, 1),
            "temporal": round(temporal_dev, 1),
            "privilege": round(privilege_dev, 1),
            "context": round(context_dev, 1)
        }

    def evaluate_contradiction(
        self,
        events: List[Dict[str, Any]],
        profile_data: Dict[str, Any],
        user_archetype: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Calculates Behavioral Contradiction Score and qualitative status.
        """
        devs = self.compute_deviations(events, profile_data, user_archetype)

        weighted_score = (
            devs["app"] * self.weights["app"] +
            devs["resource"] * self.weights["resource"] +
            devs["action"] * self.weights["action"] +
            devs["sequence"] * self.weights["sequence"] +
            devs["temporal"] * self.weights["temporal"] +
            devs["privilege"] * self.weights["privilege"] +
            devs["context"] * self.weights["context"]
        )

        final_score = round(float(np.clip(weighted_score, 0.0, 100.0)), 1)

        # Categorize
        if final_score <= settings.THRESHOLD_NORMAL:
            classification = "NORMAL"
            badge = "CONSISTENT"
        elif final_score <= settings.THRESHOLD_SUSPICIOUS:
            classification = "SUSPICIOUS"
            badge = "DEVIANT"
        elif final_score <= settings.THRESHOLD_HIGH:
            classification = "HIGH"
            badge = "HIGH_CONTRADICTION"
        else:
            classification = "CRITICAL"
            badge = "CONTRADICTORY"

        return {
            "contradiction_score": final_score,
            "classification": classification,
            "badge": badge,
            "deviations": devs,
            "weights": self.weights
        }

# Global singleton
contradiction_engine = BehavioralContradictionEngine()

