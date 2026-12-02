from typing import Dict, List, Any
from app.simulation.normal_behavior import generate_normal_session
from app.simulation.suspicious_behavior import generate_compromised_session, generate_legitimate_unusual_session

SCENARIO_DEFINITIONS = {
    "scenario_1": {
        "id": "scenario_1",
        "name": "Normal Software Engineer Session",
        "user_id": "USER001",
        "description": "Legitimate daily developer workflow accessing code editor, git, repositories, and documentation during standard working hours.",
        "authentication_status": "VALID",
        "expected_risk": "LOW",
        "sequence": ["LOGIN", "VS_CODE", "GIT", "PROJECT_REPOSITORY", "DOCUMENTATION", "LOGOUT"],
        "generator": generate_normal_session
    },
    "scenario_2": {
        "id": "scenario_2",
        "name": "Valid Account Compromise (Attacker Session)",
        "user_id": "USER001",
        "description": "Legitimate credentials used via anomalous proxy at 02:15 AM to escalate privileges, dump credential vaults, forge API tokens, and bulk exfiltrate customer records.",
        "authentication_status": "VALID",
        "expected_risk": "CRITICAL",
        "sequence": ["LOGIN", "ADMIN_PANEL", "CREDENTIAL_STORE", "TOKEN_CREATION", "SENSITIVE_RESOURCE", "LARGE_DATA_ACCESS"],
        "generator": generate_compromised_session
    },
    "scenario_3": {
        "id": "scenario_3",
        "name": "Legitimate Unusual Activity (Authorized Escalation)",
        "user_id": "USER001",
        "description": "Developer on-call inspecting admin pipeline permissions before standard code commit and doc review. Shows false-positive handling and human-in-the-loop triage.",
        "authentication_status": "VALID",
        "expected_risk": "MEDIUM",
        "sequence": ["LOGIN", "ADMIN_PANEL", "PROJECT_REPOSITORY", "DOCUMENTATION", "LOGOUT"],
        "generator": generate_legitimate_unusual_session
    },
    "scenario_4": {
        "id": "scenario_4",
        "name": "Off-Hours Rapid Automated Exfiltration",
        "user_id": "USER005",
        "description": "Data analyst credentials used at 02:30 AM via Tor exit node querying unmasked customer tables and exfiltrating data.",
        "authentication_status": "VALID",
        "expected_risk": "CRITICAL",
        "sequence": ["LOGIN", "BIGQUERY_RESTRICTED", "SQL_DATABASE", "DATA_STREAM", "SESSION_PURGE"],
        "generator": generate_compromised_session
    }
}

def get_scenario_metadata() -> List[Dict[str, Any]]:
    return [
        {
            "id": sc["id"],
            "name": sc["name"],
            "user_id": sc["user_id"],
            "description": sc["description"],
            "authentication_status": sc["authentication_status"],
            "expected_risk": sc["expected_risk"],
            "sequence": sc["sequence"]
        }
        for sc in SCENARIO_DEFINITIONS.values()
    ]

