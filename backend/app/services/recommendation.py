from typing import List, Dict, Any

class DefensiveRecommendationService:
    @staticmethod
    def generate_explanations(
        deviations: Dict[str, float],
        risk_score: float,
        events: List[Dict[str, Any]],
        user_archetype: Dict[str, Any]
    ) -> List[str]:
        """
        Synthesizes human-readable, evidence-based bullet explanations
        highlighting specific behavioral contradictions.
        """
        reasons = []

        # 1. Credential/Vault/Secret access
        credential_events = [e for e in events if "CREDENTIAL" in str(e.get("application", "")).upper() or "VAULT" in str(e.get("resource", "")).upper()]
        if credential_events:
            reasons.append(
                f"Unauthorized credential access: Accessed credential vault/secrets ({credential_events[0].get('resource')}), which is outside baseline permissions for role '{user_archetype.get('role')}'."
            )

        # 2. Sequence deviation
        if deviations.get("sequence", 0.0) >= 60.0:
            reasons.append(
                f"Severe sequence anomaly (Sequence score: {deviations.get('sequence')}/100): Observed execution trajectory diverges completely from learned canonical transitions."
            )

        # 3. Privilege deviation
        if deviations.get("privilege", 0.0) >= 50.0:
            reasons.append(
                f"Privilege escalation anomaly: Session performed administrative/root actions requiring elevated authority inconsistent with typical role baseline (allowed: level {user_archetype.get('allowed_privilege')})."
            )

        # 4. Temporal deviation
        if deviations.get("temporal", 0.0) >= 40.0:
            reasons.append(
                f"Temporal anomaly: Session initiated outside standard working hours ({user_archetype.get('typical_login_start')} - {user_archetype.get('typical_login_end')})."
            )

        # 5. Network / Device Context deviation
        proxy_events = [e for e in events if "PROXY" in str(e.get("location_category", "")).upper() or "UNKNOWN" in str(e.get("device", "")).upper()]
        if proxy_events:
            reasons.append(
                f"Context contradiction: Observed traffic originating from unrecognized device '{proxy_events[0].get('device')}' via anonymous/untrusted routing."
            )

        # 6. High Data Volume / Exfiltration
        high_vol_events = [e for e in events if float(e.get("data_volume", 0.0)) > 200.0]
        if high_vol_events:
            reasons.append(
                f"Mass data movement: Bulk data access of {high_vol_events[0].get('data_volume')} MB detected on sensitive endpoint."
            )

        # Fallback if low risk
        if not reasons:
            reasons.append("Behavioral actions, temporal patterns, and accessed applications conform to normal baseline profile.")

        return reasons

    @staticmethod
    def generate_recommendation(risk_score: float, risk_level: str) -> Dict[str, Any]:
        """
        Provides proportionate, defensive cybersecurity recommendations
        without destructive real-world account lockouts.
        """
        if risk_level == "LOW":
            action = "Continue Passive Monitoring"
            description = "No anomalous contradiction detected. Continue passive telemetry collection."
            tier = 1
            suggested_controls = ["Passive event logging", "Baseline profiling"]
        elif risk_level == "MEDIUM":
            action = "Elevate Telemetry & Flag for Triage"
            description = "Unusual activity detected that diverges from historical norms. Increase audit logging frequency and prompt for in-band verification if privileged tasks persist."
            tier = 2
            suggested_controls = ["Increase telemetry granularity", "Flag session in SOC queue", "Check change ticket registry"]
        elif risk_level == "HIGH":
            action = "Challenge with Step-Up MFA & Restrict Sensitive Actions"
            description = "High behavioral contradiction observed despite valid authentication. Recommend triggering secondary hardware token or biometric verification and throttling high-impact endpoints."
            tier = 3
            suggested_controls = ["Prompt for step-up MFA challenge", "Isolate write access to credential stores", "Notify incident response analyst"]
        else: # CRITICAL
            action = "Recommend Immediate Session Review & Containment"
            description = "Critical behavioral contradiction indicating likely credential compromise or active lateral movement. Recommend suspending session privileges, revoking temporary API tokens, and alerting the on-call SOC team for manual forensic authorization."
            tier = 4
            suggested_controls = ["Quarantine active session tokens", "Enforce full re-authentication with out-of-band MFA", "Contain lateral network egress", "Freeze temporary cloud IAM roles"]

        return {
            "recommended_action": action,
            "description": description,
            "severity_tier": tier,
            "suggested_controls": suggested_controls,
            "is_automated_enforcement": False,
            "disclaimer": "Defensive recommendation only; requires SOC operator confirmation."
        }

