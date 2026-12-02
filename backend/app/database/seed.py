from datetime import datetime, timedelta, timezone
import random
from sqlalchemy.orm import Session
from app.database.database import engine, Base, SessionLocal
from app.database.models import User, Session as DBSession, Event, BehavioralProfile
from app.simulation.normal_behavior import USER_ARCHETYPES, generate_normal_session
from app.services.behavioral_profile import BehavioralProfileService

def seed_database():
    """Initializes tables and seeds synthetic users, profiles, and historical sessions."""
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    try:
        # Check if users already exist
        existing_count = db.query(User).count()
        if existing_count >= 6:
            print(f"[Seed] Database already seeded with {existing_count} users.")
            return

        print("[Seed] Seeding 6 synthetic users and behavioral profiles...")
        
        for user_id, arch in USER_ARCHETYPES.items():
            user = db.query(User).filter(User.id == user_id).first()
            if not user:
                user = User(
                    id=user_id,
                    username=arch["username"],
                    role=arch["role"],
                    department=arch["department"],
                    typical_login_start=arch["typical_login_start"],
                    typical_login_end=arch["typical_login_end"],
                    risk_baseline=arch["risk_baseline"]
                )
                db.add(user)
                db.commit()
                db.refresh(user)

            # Initialize behavioral profile
            BehavioralProfileService.initialize_default_profile(db, user)

            # Seed 5 historical normal sessions for each user over the past 7 days
            for s_idx in range(5):
                sess_id = f"HIST-{user_id}-S{s_idx + 1}"
                if not db.query(DBSession).filter(DBSession.id == sess_id).first():
                    day_offset = random.randint(1, 7)
                    base_date = datetime.now(timezone.utc) - timedelta(days=day_offset)
                    start_hour = int(arch["typical_login_start"].split(":")[0])
                    sess_start = base_date.replace(hour=start_hour, minute=random.randint(5, 30), second=0)

                    db_sess = DBSession(
                        id=sess_id,
                        user_id=user_id,
                        start_time=sess_start,
                        end_time=sess_start + timedelta(minutes=random.randint(45, 180)),
                        authentication_status="VALID",
                        behavioral_score=round(random.uniform(2.0, 12.0), 1),
                        contradiction_score=round(random.uniform(1.0, 15.0), 1),
                        anomaly_score=round(random.uniform(5.0, 18.0), 1),
                        risk_score=round(random.uniform(4.0, 16.0), 1),
                        risk_level="LOW",
                        hypothesis="Legitimate normal activity",
                        confidence=round(random.uniform(0.85, 0.98), 2),
                        status="COMPLETED"
                    )
                    db.add(db_sess)
                    db.commit()

                    # Generate and add events
                    raw_events = generate_normal_session(user_id, sess_id, base_time=sess_start)
                    for revt in raw_events:
                        db_evt = Event(
                            user_id=user_id,
                            session_id=sess_id,
                            timestamp=revt["timestamp"],
                            action=revt["action"],
                            application=revt["application"],
                            resource=revt["resource"],
                            device=revt["device"],
                            location_category=revt["location_category"],
                            privilege_level=revt["privilege_level"],
                            data_volume=revt["data_volume"],
                            event_risk=revt["event_risk"]
                        )
                        db.add(db_evt)
                    db.commit()

        print("[Seed] Successfully initialized users, profiles, and historical sessions.")

    finally:
        db.close()

if __name__ == "__main__":
    seed_database()

