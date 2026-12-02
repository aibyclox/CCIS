import pytest
from app.database.database import SessionLocal
from app.database.models import User, Session as SessionModel, Event, BehavioralProfile

def test_database_seeding_and_integrity():
    db = SessionLocal()
    try:
        users = db.query(User).all()
        assert len(users) >= 6, "Expected at least 6 synthetic users"
        
        # Check Alex (USER001)
        user1 = db.query(User).filter(User.id == "USER001").first()
        assert user1 is not None
        assert user1.role == "Software Engineer"
        
        # Check profiles
        profile1 = db.query(BehavioralProfile).filter(BehavioralProfile.user_id == "USER001").first()
        assert profile1 is not None
        assert "VS_CODE" in (profile1.common_applications or {})

        # Check sessions exist
        sessions = db.query(SessionModel).filter(SessionModel.user_id == "USER001").all()
        assert len(sessions) > 0
    finally:
        db.close()

