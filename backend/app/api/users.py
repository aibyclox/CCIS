from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Dict, Any
from app.database.database import get_db
from app.database.models import User, BehavioralProfile
from app.services.behavioral_profile import BehavioralProfileService
from app.simulation.normal_behavior import USER_ARCHETYPES

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("", response_model=List[Dict[str, Any]])
def list_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
    results = []
    for u in users:
        profile = db.query(BehavioralProfile).filter(BehavioralProfile.user_id == u.id).first()
        consistency = BehavioralProfileService.calculate_consistency_score(profile) if profile else 90.0
        results.append({
            "id": u.id,
            "username": u.username,
            "role": u.role,
            "department": u.department,
            "typical_login_start": u.typical_login_start,
            "typical_login_end": u.typical_login_end,
            "risk_baseline": u.risk_baseline,
            "consistency_score": consistency,
            "created_at": u.created_at.isoformat() if u.created_at else None
        })
    return results

@router.get("/{user_id}", response_model=Dict[str, Any])
def get_user(user_id: str, db: Session = Depends(get_db)):
    u = db.query(User).filter(User.id == user_id).first()
    if not u:
        raise HTTPException(status_code=404, detail=f"User {user_id} not found")
    
    profile = db.query(BehavioralProfile).filter(BehavioralProfile.user_id == u.id).first()
    consistency = BehavioralProfileService.calculate_consistency_score(profile) if profile else 90.0
    
    return {
        "id": u.id,
        "username": u.username,
        "role": u.role,
        "department": u.department,
        "typical_login_start": u.typical_login_start,
        "typical_login_end": u.typical_login_end,
        "risk_baseline": u.risk_baseline,
        "consistency_score": consistency,
        "created_at": u.created_at.isoformat() if u.created_at else None
    }

@router.get("/{user_id}/behavior", response_model=Dict[str, Any])
def get_user_behavior_dna(user_id: str, db: Session = Depends(get_db)):
    u = db.query(User).filter(User.id == user_id).first()
    if not u:
        raise HTTPException(status_code=404, detail=f"User {user_id} not found")

    profile = db.query(BehavioralProfile).filter(BehavioralProfile.user_id == u.id).first()
    if not profile:
        profile = BehavioralProfileService.initialize_default_profile(db, u)

    archetype = USER_ARCHETYPES.get(user_id, USER_ARCHETYPES["USER001"])
    consistency = BehavioralProfileService.calculate_consistency_score(profile)

    return {
        "user_id": u.id,
        "username": u.username,
        "role": u.role,
        "department": u.department,
        "typical_login_window": f"{u.typical_login_start} - {u.typical_login_end}",
        "consistency_score": consistency,
        "common_applications": profile.common_applications or archetype["applications"],
        "common_resources": profile.common_resources or archetype["resources"],
        "common_actions": profile.common_actions or archetype["actions"],
        "common_sequences": profile.common_sequences or archetype["canonical_sequences"],
        "login_time_distribution": profile.login_time_distribution or {},
        "session_duration_distribution": profile.session_duration_distribution or {},
        "privilege_patterns": profile.privilege_patterns or {},
        "device_patterns": profile.device_patterns or {},
        "primary_device": archetype.get("device", "DEV-WORKSTATION-01"),
        "primary_location": archetype.get("primary_location", "OFFICE_INTERNAL"),
        "allowed_privilege": archetype.get("allowed_privilege", 1),
        "updated_at": profile.updated_at.isoformat() if profile.updated_at else None
    }

