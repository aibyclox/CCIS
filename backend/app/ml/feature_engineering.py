import math
from typing import List, Dict, Any
import numpy as np
from app.ml.preprocessing import extract_event_features, assess_resource_sensitivity, compute_temporal_deviation

def extract_session_features(events: List[Dict[str, Any]], user_start="09:00", user_end="18:00") -> np.ndarray:
    """
    Aggregates a list of session events into a fixed-length session-level vector
    for classical anomaly detectors (e.g. Isolation Forest).
    Length: 12 features
    """
    if not events:
        return np.zeros(12, dtype=np.float32)

    event_count = len(events)
    sensitivities = [assess_resource_sensitivity(e.get("resource", "")) for e in events]
    privileges = [float(e.get("privilege_level", 1)) for e in events]
    volumes = [float(e.get("data_volume", 0.0)) for e in events]
    temp_devs = [compute_temporal_deviation(e.get("timestamp"), user_start, user_end) for e in events]
    
    devices = [1.0 if "UNKNOWN" in str(e.get("device", "")).upper() or "EXTERNAL" in str(e.get("device", "")).upper() else 0.0 for e in events]
    locations = [1.0 if "PROXY" in str(e.get("location_category", "")).upper() or "ANONYMOUS" in str(e.get("location_category", "")).upper() else 0.0 for e in events]

    # Velocity: events per minute
    first_time = events[0].get("timestamp")
    last_time = events[-1].get("timestamp")
    if first_time and last_time and last_time > first_time:
        duration_mins = max(0.5, (last_time - first_time).total_seconds() / 60.0)
        velocity = event_count / duration_mins
    else:
        velocity = 1.0

    features = [
        min(1.0, event_count / 20.0),
        float(np.mean(sensitivities)),
        float(np.max(sensitivities)),
        float(np.max(privileges)) / 3.0,
        min(1.0, math.log1p(sum(volumes)) / 8.0),
        float(np.mean(temp_devs)) / 100.0,
        float(np.max(temp_devs)) / 100.0,
        float(np.mean(devices)),
        float(np.mean(locations)),
        min(1.0, velocity / 10.0),
        float(len(set(e.get("application", "") for e in events))) / 10.0,
        float(len(set(e.get("action", "") for e in events))) / 10.0
    ]

    return np.array(features, dtype=np.float32)

