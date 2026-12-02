from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Dict, Any, Optional
from app.database.database import get_db
from app.database.models import Session as SessionModel, Event, User, AnalysisResult

router = APIRouter(prefix="/sessions", tags=["Sessions"])

@router.get("", response_model=List[Dict[str, Any]])
def list_sessions(
    user_id: Optional[str] = None,
    status: Optional[str] = None,
    limit: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db)
):
    query = db.query(SessionModel)
    if user_id:
        query = query.filter(SessionModel.user_id == user_id)
    if status:
        query = query.filter(SessionModel.status == status)

    sessions = query.order_by(SessionModel.start_time.desc()).limit(limit).all()
    results = []
    for s in sessions:
        user = db.query(User).filter(User.id == s.user_id).first()
        event_count = db.query(Event).filter(Event.session_id == s.id).count()
        results.append({
            "id": s.id,
            "user_id": s.user_id,
            "username": user.username if user else s.user_id,
            "user_role": user.role if user else "Unknown",
            "start_time": s.start_time.isoformat() if s.start_time else None,
            "end_time": s.end_time.isoformat() if s.end_time else None,
            "authentication_status": s.authentication_status,
            "contradiction_score": s.contradiction_score,
            "anomaly_score": s.anomaly_score,
            "risk_score": s.risk_score,
            "risk_level": s.risk_level,
            "hypothesis": s.hypothesis,
            "confidence": s.confidence,
            "status": s.status,
            "event_count": event_count
        })
    return results

@router.get("/{session_id}", response_model=Dict[str, Any])
def get_session(session_id: str, db: Session = Depends(get_db)):
    s = db.query(SessionModel).filter(SessionModel.id == session_id).first()
    if not s:
        raise HTTPException(status_code=404, detail=f"Session {session_id} not found")

    user = db.query(User).filter(User.id == s.user_id).first()
    events = db.query(Event).filter(Event.session_id == s.id).order_by(Event.timestamp.asc()).all()
    analysis = db.query(AnalysisResult).filter(AnalysisResult.session_id == s.id).first()

    return {
        "id": s.id,
        "user_id": s.user_id,
        "username": user.username if user else s.user_id,
        "user_role": user.role if user else "Unknown",
        "start_time": s.start_time.isoformat() if s.start_time else None,
        "end_time": s.end_time.isoformat() if s.end_time else None,
        "authentication_status": s.authentication_status,
        "contradiction_score": s.contradiction_score,
        "anomaly_score": s.anomaly_score,
        "risk_score": s.risk_score,
        "risk_level": s.risk_level,
        "hypothesis": s.hypothesis,
        "confidence": s.confidence,
        "status": s.status,
        "events": [
            {
                "id": e.id,
                "timestamp": e.timestamp.isoformat() if e.timestamp else None,
                "action": e.action,
                "application": e.application,
                "resource": e.resource,
                "device": e.device,
                "location_category": e.location_category,
                "privilege_level": e.privilege_level,
                "data_volume": e.data_volume,
                "event_risk": e.event_risk
            }
            for e in events
        ],
        "analysis": {
            "sequence_score": analysis.sequence_score if analysis else 0.0,
            "application_deviation": analysis.application_deviation if analysis else 0.0,
            "resource_deviation": analysis.resource_deviation if analysis else 0.0,
            "action_deviation": analysis.action_deviation if analysis else 0.0,
            "temporal_deviation": analysis.temporal_deviation if analysis else 0.0,
            "privilege_deviation": analysis.privilege_deviation if analysis else 0.0,
            "context_deviation": analysis.context_deviation if analysis else 0.0,
            "contradiction_score": analysis.contradiction_score if analysis else s.contradiction_score,
            "hypothesis_probabilities": analysis.hypothesis_probabilities if analysis else {},
            "counterfactual_result": analysis.counterfactual_result if analysis else {},
            "recommendation": analysis.recommendation if analysis else {},
            "explanation": analysis.explanation if analysis else []
        } if analysis else None
    }

