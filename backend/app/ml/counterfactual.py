from typing import List, Dict, Any
from copy import deepcopy
from app.ml.contradiction_engine import contradiction_engine

class CounterfactualReasoningEngine:
    """
    Synthesizes minimal interventions to an observed session to identify
    what changes would revert the session towards the user's established behavioral baseline.
    """

    def generate_counterfactual_explanation(
        self,
        events: List[Dict[str, Any]],
        profile_data: Dict[str, Any],
        user_archetype: Dict[str, Any],
        original_contradiction_score: float
    ) -> Dict[str, Any]:
        """
        Computes the counterfactual trajectory, reconstructed score,
        and per-event deviation contribution.
        """
        if not events:
            return {
                "original_contradiction": 0.0,
                "counterfactual_contradiction": 0.0,
                "score_delta": 0.0,
                "observed_sequence": [],
                "counterfactual_sequence": [],
                "highest_contributing_events": [],
                "explanation": "No events in session to construct counterfactual."
            }

        observed_sequence = [e.get("application") or e.get("action") for e in events]
        canonical_sequences = profile_data.get("common_sequences") or user_archetype.get("canonical_sequences") or []
        
        # Select best matching canonical baseline sequence
        if canonical_sequences:
            counterfactual_sequence = canonical_sequences[0]
        else:
            counterfactual_sequence = ["LOGIN", "VS_CODE", "GIT", "LOGOUT"]

        # 1. Leave-one-out event sensitivity analysis:
        # Determine how much each individual event contributed to the contradiction score
        event_contributions = []
        for idx, event in enumerate(events):
            # Evaluate session without this event
            subset = [e for i, e in enumerate(events) if i != idx]
            if subset:
                eval_sub = contradiction_engine.evaluate_contradiction(subset, profile_data, user_archetype)
                sub_score = eval_sub["contradiction_score"]
                delta = max(0.0, original_contradiction_score - sub_score)
            else:
                delta = original_contradiction_score

            event_contributions.append({
                "index": idx + 1,
                "action": event.get("action"),
                "application": event.get("application"),
                "resource": event.get("resource"),
                "marginal_contradiction_impact": round(delta, 1),
                "is_outlier": delta > 12.0 or event.get("privilege_level", 1) > user_archetype.get("allowed_privilege", 1)
            })

        # Sort by impact
        top_culprits = sorted(event_contributions, key=lambda x: x["marginal_contradiction_impact"], reverse=True)

        # 2. Construct the synthetic counterfactual session
        # Replace anomalous apps/resources with user's top typical apps
        common_apps = list((profile_data.get("common_applications") or {}).keys()) or ["VS_CODE"]
        common_res = list((profile_data.get("common_resources") or {}).keys()) or ["src/main.py"]
        
        cf_events = []
        for idx, event in enumerate(events):
            cf_evt = deepcopy(event)
            # Revert device and location to known normal
            cf_evt["device"] = user_archetype.get("device", "DEV-WORKSTATION-01")
            cf_evt["location_category"] = user_archetype.get("primary_location", "OFFICE_INTERNAL")
            cf_evt["privilege_level"] = user_archetype.get("allowed_privilege", 1)
            cf_evt["data_volume"] = min(float(cf_evt.get("data_volume", 1.0)), 10.0)

            # Revert application/resource if deviant
            app = cf_evt.get("application")
            if app not in common_apps:
                cf_evt["application"] = common_apps[idx % len(common_apps)]
                cf_evt["resource"] = common_res[idx % len(common_res)]
                cf_evt["action"] = "READ_CODE" if "DEV" in user_archetype.get("role", "").upper() else "VIEW_METRICS"

            cf_events.append(cf_evt)

        # Evaluate counterfactual contradiction score
        cf_eval = contradiction_engine.evaluate_contradiction(cf_events, profile_data, user_archetype)
        cf_score = cf_eval["contradiction_score"]
        score_delta = round(original_contradiction_score - cf_score, 1)

        # Build human-readable counterfactual advice
        top_deviant_apps = [c["application"] for c in top_culprits[:2] if c["is_outlier"]]
        if top_deviant_apps:
            reversion_text = (
                f"Replacing non-baseline calls ({', '.join(top_deviant_apps)}) with typical applications "
                f"({', '.join(common_apps[:2])}) and resetting network origin reduces contradiction by {score_delta} points."
            )
        else:
            reversion_text = "The session is already aligned closely with the user's historical behavioral DNA."

        return {
            "original_contradiction": round(original_contradiction_score, 1),
            "counterfactual_contradiction": round(cf_score, 1),
            "score_delta": score_delta,
            "observed_sequence": observed_sequence,
            "counterfactual_sequence": counterfactual_sequence,
            "highest_contributing_events": top_culprits[:4],
            "explanation": reversion_text
        }

# Global singleton
counterfactual_engine = CounterfactualReasoningEngine()

