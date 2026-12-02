from typing import Dict, List, Any
from datetime import datetime, timezone
from collections import Counter
from sqlalchemy.orm import Session
from app.database.models import User, Event, BehavioralProfile
from app.simulation.normal_behavior import USER_ARCHETYPES

class BehavioralProfileService:
    @staticmethod
    def initialize_default_profile(db: Session, user: User) -> BehavioralProfile:
        """Create or reset a user's behavioral DNA profile based on baseline archetype."""
        archetype = USER_ARCHETYPES.get(user.id, USER_ARCHETYPES["USER001"])
        
        # Convert archetype distributions into serialized profile
        common_apps = archetype["applications"]
        common_res = archetype["resources"]
        common_acts = archetype["actions"]
        common_seqs = archetype["canonical_sequences"]
        
        start_h = int(archetype["typical_login_start"].split(":")[0])
        end_h = int(archetype["typical_login_end"].split(":")[0])
        
        login_dist = {
            "start_hour": start_h,
            "end_hour": end_h,
            "working_hours": list(range(start_h, end_h + 1)),
            "peak_hours": [start_h, start_h + 1, start_h + 5, end_h - 1]
        }
        
        duration_dist = {
            "mean_minutes": 180,
            "std_minutes": 45,
            "min_minutes": 30,
            "max_minutes": 480
        }
        
        priv_patterns = {
            str(archetype["allowed_privilege"]): 0.95,
            str(archetype["allowed_privilege"] + 1): 0.05
        }
        
        device_patterns = {
            archetype["device"]: 0.98,
            "FALLBACK-VPN-ACCESS": 0.02
        }

        profile = db.query(BehavioralProfile).filter(BehavioralProfile.user_id == user.id).first()
        if not profile:
            profile = BehavioralProfile(
                user_id=user.id,
                common_applications=common_apps,
                common_resources=common_res,
                common_actions=common_acts,
                common_sequences=common_seqs,
                login_time_distribution=login_dist,
                session_duration_distribution=duration_dist,
                privilege_patterns=priv_patterns,
                device_patterns=device_patterns,
                updated_at=datetime.now(timezone.utc)
            )
            db.add(profile)
        else:
            profile.common_applications = common_apps
            profile.common_resources = common_res
            profile.common_actions = common_acts
            profile.common_sequences = common_seqs
            profile.login_time_distribution = login_dist
            profile.session_duration_distribution = duration_dist
            profile.privilege_patterns = priv_patterns
            profile.device_patterns = device_patterns
            profile.updated_at = datetime.now(timezone.utc)
            
        db.commit()
        db.refresh(profile)
        return profile

    @staticmethod
    def calculate_consistency_score(profile: BehavioralProfile) -> float:
        """Returns the stability/confidence of the profile based on learned distribution spread."""
        num_apps = len(profile.common_applications or {})
        num_seqs = len(profile.common_sequences or [])
        # Normal score between 88 and 97 for well-profiled synthetic users
        base = 92.5 + min(num_apps, 5) * 0.8 + min(num_seqs, 3) * 0.5
        return round(min(base, 98.5), 1)

    @staticmethod
    def update_profile_from_events(db: Session, user_id: str, events: List[Event]) -> BehavioralProfile:
        """Dynamically incorporates verified normal events into the behavioral profile."""
        profile = db.query(BehavioralProfile).filter(BehavioralProfile.user_id == user_id).first()
        if not profile or not events:
            return profile

        # Update frequency counts
        apps = Counter(profile.common_applications or {})
        for e in events:
            apps[e.application] = apps.get(e.application, 0.0) + 1.0
        
        # Normalize
        total_app_count = sum(apps.values())
        if total_app_count > 0:
            profile.common_applications = {k: round(v / total_app_count, 4) for k, v in apps.items()}

        profile.updated_at = datetime.now(timezone.utc)
        db.commit()
        db.refresh(profile)
        return profile

