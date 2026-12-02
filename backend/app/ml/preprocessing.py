import math
from typing import Dict, List, Any
import numpy as np

# Sensitivity scoring dictionary for known and unknown resource patterns
SENSITIVE_RESOURCE_KEYWORDS = {
    "vault": 0.95,
    "secret": 0.95,
    "credential": 0.95,
    "pii": 0.90,
    "financial": 0.85,
    "root": 0.90,
    "key": 0.85,
    "audit": 0.50,
    "iam": 0.70,
    "exfil": 0.95,
    "dump": 0.90,
    "db": 0.40,
    "customer": 0.60
}

KNOWN_ACTIONS = [
    "LOGIN", "LOGOUT", "READ_CODE", "COMMIT_CODE", "TEST_BUILD", "REVIEW_DOC",
    "VIEW_PROFILE", "UPDATE_RECORD", "SEND_EMAIL", "DOWNLOAD_RESUME",
    "VIEW_METRICS", "RECONCILE_ENTRY", "RUN_AUDIT_REPORT", "APPROVE_EXPENSE",
    "INSPECT_METRICS", "ROTATE_CERTIFICATE", "REVIEW_ACCESS_LOG", "PROVISION_RESOURCE",
    "EXECUTE_QUERY", "EXPORT_AGGREGATE", "VIEW_VISUALIZATION",
    "VIEW_TICKET", "UPDATE_ROADMAP", "ADD_COMMENT",
    "ELEVATE_SESSION", "QUERY_SECRETS", "GENERATE_PERSISTENT_KEY", "BULK_EXPORT", "EXPORT_EXTERNAL"
]

KNOWN_APPLICATIONS = [
    "VS_CODE", "GIT", "PROJECT_REPOSITORY", "DOCUMENTATION", "TERMINAL",
    "HR_PORTAL", "EMAIL", "EMPLOYEE_DATABASE", "DOCUMENTS",
    "FINANCE_DASHBOARD", "REPORTS", "ACCOUNTING_APP", "SPREADSHEET_ENGINE",
    "ADMIN_PANEL", "SYSTEM_MONITORING", "USER_MANAGEMENT", "CLOUD_CONSOLE", "BASTION_SSH",
    "ANALYTICS_DASHBOARD", "SQL_DATABASE", "JUPYTER_HUB",
    "DASHBOARD", "PROJECT_MANAGEMENT",
    "SSO_PORTAL", "CREDENTIAL_STORE", "TOKEN_CREATION", "SENSITIVE_RESOURCE", "LARGE_DATA_ACCESS"
]

ACTION_MAP = {act: idx for idx, act in enumerate(KNOWN_ACTIONS)}
APP_MAP = {app: idx for idx, app in enumerate(KNOWN_APPLICATIONS)}

def assess_resource_sensitivity(resource_str: str) -> float:
    """Calculates sensitivity score [0.0, 1.0] for a resource URI."""
    lower_res = (resource_str or "").lower()
    score = 0.1
    for kw, weight in SENSITIVE_RESOURCE_KEYWORDS.items():
        if kw in lower_res:
            score = max(score, weight)
    return score

def compute_temporal_deviation(timestamp, typical_start_str: str, typical_end_str: str) -> float:
    """
    Computes deviation score [0.0, 100.0] based on whether event occurs
    within user's typical login working hours.
    """
    try:
        start_h = int(typical_start_str.split(":")[0])
        end_h = int(typical_end_str.split(":")[0])
    except Exception:
        start_h, end_h = 9, 18

    hour = timestamp.hour + timestamp.minute / 60.0

    if start_h <= hour <= end_h:
        return 0.0  # Completely normal
    
    # Distance to working hours window
    dist_before = (start_h - hour) % 24
    dist_after = (hour - end_h) % 24
    min_dist = min(dist_before, dist_after)
    
    # Scale: max distance is ~12 hours -> 100
    deviation = min(100.0, (min_dist / 6.0) * 100.0)
    return round(deviation, 2)

def extract_event_features(event: Dict[str, Any], user_typical_start="09:00", user_typical_end="18:00") -> np.ndarray:
    """
    Converts a single event dict into a standardized numerical feature vector:
    [
      sin_hour, cos_hour, day_of_week,
      action_idx, app_idx,
      resource_sensitivity,
      privilege_level,
      log_data_volume,
      device_deviation,
      location_deviation,
      temporal_deviation
    ]
    """
    ts = event.get("timestamp")
    hour = ts.hour if ts else 12
    dow = ts.weekday() if ts else 2

    # Cyclical hour encoding
    sin_hour = math.sin(2 * math.pi * hour / 24.0)
    cos_hour = math.cos(2 * math.pi * hour / 24.0)

    action_idx = ACTION_MAP.get(event.get("action"), len(KNOWN_ACTIONS))
    app_idx = APP_MAP.get(event.get("application"), len(KNOWN_APPLICATIONS))

    res_sensitivity = assess_resource_sensitivity(event.get("resource", ""))
    privilege = float(event.get("privilege_level", 1))
    
    data_vol = float(event.get("data_volume", 1.0))
    log_data_vol = math.log1p(max(0.0, data_vol))

    # Device & Location flags
    device = event.get("device", "")
    dev_dev = 1.0 if "UNKNOWN" in device.upper() or "EXTERNAL" in device.upper() else 0.0
    
    loc = event.get("location_category", "")
    loc_dev = 1.0 if "PROXY" in loc.upper() or "EXTERNAL" in loc.upper() else (0.4 if "VPN" in loc.upper() else 0.0)

    temp_dev = compute_temporal_deviation(ts, user_typical_start, user_typical_end) / 100.0

    return np.array([
        sin_hour,
        cos_hour,
        dow / 6.0,
        action_idx / float(len(KNOWN_ACTIONS) + 1),
        app_idx / float(len(KNOWN_APPLICATIONS) + 1),
        res_sensitivity,
        privilege / 3.0,
        min(1.0, log_data_vol / 7.0),
        dev_dev,
        loc_dev,
        temp_dev
    ], dtype=np.float32)

