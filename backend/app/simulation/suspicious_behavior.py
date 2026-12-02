from datetime import datetime, timedelta, timezone
from typing import Dict, List, Any

def generate_compromised_session(user_id: str, session_id: str, base_time: datetime = None) -> List[Dict[str, Any]]:
    """
    Valid credentials, but attacker performs malicious lateral movement,
    credential discovery, and sensitive exfiltration.
    """
    if base_time is None:
        base_time = datetime.now(timezone.utc).replace(hour=2, minute=15, second=0)  # Unusual off-hours timestamp (02:15 AM)
    
    current_time = base_time

    # Sequence: LOGIN -> ADMIN_PANEL -> CREDENTIAL_STORE -> TOKEN_CREATION -> SENSITIVE_RESOURCE -> LARGE_DATA_ACCESS
    steps = [
        {
            "action": "LOGIN",
            "application": "SSO_PORTAL",
            "resource": "auth://corp/sso",
            "device": "EXTERNAL-UNKNOWN-DEVICE",
            "location_category": "ANONYMOUS_PROXY",
            "privilege_level": 1,
            "data_volume": 0.05,
            "event_risk": 25.0
        },
        {
            "action": "ELEVATE_SESSION",
            "application": "ADMIN_PANEL",
            "resource": "iam://master/security_tokens",
            "device": "EXTERNAL-UNKNOWN-DEVICE",
            "location_category": "ANONYMOUS_PROXY",
            "privilege_level": 3,
            "data_volume": 12.0,
            "event_risk": 75.0
        },
        {
            "action": "QUERY_SECRETS",
            "application": "CREDENTIAL_STORE",
            "resource": "vault://production/db_credentials",
            "device": "EXTERNAL-UNKNOWN-DEVICE",
            "location_category": "ANONYMOUS_PROXY",
            "privilege_level": 3,
            "data_volume": 45.0,
            "event_risk": 88.0
        },
        {
            "action": "GENERATE_PERSISTENT_KEY",
            "application": "TOKEN_CREATION",
            "resource": "iam://api_keys/root_service_account",
            "device": "EXTERNAL-UNKNOWN-DEVICE",
            "location_category": "ANONYMOUS_PROXY",
            "privilege_level": 3,
            "data_volume": 2.5,
            "event_risk": 92.0
        },
        {
            "action": "BULK_EXPORT",
            "application": "SENSITIVE_RESOURCE",
            "resource": "db://customers/financial_pii_dump",
            "device": "EXTERNAL-UNKNOWN-DEVICE",
            "location_category": "ANONYMOUS_PROXY",
            "privilege_level": 3,
            "data_volume": 850.0,  # 850 MB mass dump
            "event_risk": 96.0
        },
        {
            "action": "EXPORT_EXTERNAL",
            "application": "LARGE_DATA_ACCESS",
            "resource": "cloud://blob_storage/exfil_staging.tar.gz",
            "device": "EXTERNAL-UNKNOWN-DEVICE",
            "location_category": "ANONYMOUS_PROXY",
            "privilege_level": 3,
            "data_volume": 1420.0, # 1.42 GB
            "event_risk": 98.0
        }
    ]

    events = []
    for s in steps:
        current_time += timedelta(seconds=12)
        evt = {
            "user_id": user_id,
            "session_id": session_id,
            "timestamp": current_time,
            "action": s["action"],
            "application": s["application"],
            "resource": s["resource"],
            "device": s["device"],
            "location_category": s["location_category"],
            "privilege_level": s["privilege_level"],
            "data_volume": s["data_volume"],
            "event_risk": s["event_risk"]
        }
        events.append(evt)

    return events


def generate_legitimate_unusual_session(user_id: str, session_id: str, base_time: datetime = None) -> List[Dict[str, Any]]:
    """
    Authorized unusual activity (e.g. developer on-call or reviewing admin permissions).
    Unusual compared to baseline, but contains authorized contextual overlap.
    """
    if base_time is None:
        base_time = datetime.now(timezone.utc).replace(hour=11, minute=30, second=0)

    current_time = base_time

    # Sequence: LOGIN -> ADMIN_PANEL -> PROJECT_REPOSITORY -> DOCUMENTATION -> LOGOUT
    steps = [
        {
            "action": "LOGIN",
            "application": "VS_CODE",
            "resource": "auth://session/token",
            "device": "DEV-LAPTOP-MAC01",
            "location_category": "OFFICE_INTERNAL",
            "privilege_level": 1,
            "data_volume": 0.05,
            "event_risk": 5.0
        },
        {
            "action": "READ_AUDIT",
            "application": "ADMIN_PANEL",
            "resource": "iam://audit/pipeline_permissions",
            "device": "DEV-LAPTOP-MAC01",
            "location_category": "OFFICE_INTERNAL",
            "privilege_level": 2,
            "data_volume": 4.5,
            "event_risk": 45.0
        },
        {
            "action": "COMMIT_CODE",
            "application": "PROJECT_REPOSITORY",
            "resource": "git://repo/main/ci_fix",
            "device": "DEV-LAPTOP-MAC01",
            "location_category": "OFFICE_INTERNAL",
            "privilege_level": 1,
            "data_volume": 8.0,
            "event_risk": 15.0
        },
        {
            "action": "REVIEW_DOC",
            "application": "DOCUMENTATION",
            "resource": "docs/architecture.md",
            "device": "DEV-LAPTOP-MAC01",
            "location_category": "OFFICE_INTERNAL",
            "privilege_level": 1,
            "data_volume": 1.2,
            "event_risk": 5.0
        },
        {
            "action": "LOGOUT",
            "application": "VS_CODE",
            "resource": "auth://session/close",
            "device": "DEV-LAPTOP-MAC01",
            "location_category": "OFFICE_INTERNAL",
            "privilege_level": 1,
            "data_volume": 0.01,
            "event_risk": 2.0
        }
    ]

    events = []
    for s in steps:
        current_time += timedelta(seconds=25)
        evt = {
            "user_id": user_id,
            "session_id": session_id,
            "timestamp": current_time,
            "action": s["action"],
            "application": s["application"],
            "resource": s["resource"],
            "device": s["device"],
            "location_category": s["location_category"],
            "privilege_level": s["privilege_level"],
            "data_volume": s["data_volume"],
            "event_risk": s["event_risk"]
        }
        events.append(evt)

    return events

