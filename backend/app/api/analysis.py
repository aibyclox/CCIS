from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from typing import Dict, Any, List
from app.database.database import get_db
from app.database.models import Session as SessionModel, AnalysisResult, User
from app.services.session_analyzer import SessionAnalyzerService

router = APIRouter(tags=["Analysis"])

@router.post("/analyze/session", response_model=Dict[str, Any])
def trigger_session_analysis(
    session_id: str = Body(..., embed=True),
    db: Session = Depends(get_db)
):
    try:
        return SessionAnalyzerService.analyze_session(db, session_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("/alerts", response_model=List[Dict[str, Any]])
def get_alerts(db: Session = Depends(get_db)):
    high_risk_sessions = db.query(SessionModel).filter(SessionModel.risk_score >= 50.0).order_by(SessionModel.risk_score.desc()).limit(20).all()
    results = []
    for s in high_risk_sessions:
        u = db.query(User).filter(User.id == s.user_id).first()
        results.append({
            "session_id": s.id,
            "user_id": s.user_id,
            "username": u.username if u else s.user_id,
            "user_role": u.role if u else "Unknown",
            "timestamp": s.start_time.isoformat() if s.start_time else None,
            "authentication_status": s.authentication_status,
            "risk_score": s.risk_score,
            "risk_level": s.risk_level,
            "contradiction_score": s.contradiction_score,
            "top_hypothesis": s.hypothesis,
            "confidence": s.confidence
        })
    return results

@router.get("/explanations/{session_id}", response_model=Dict[str, Any])
def get_explanation(session_id: str, db: Session = Depends(get_db)):
    analysis = db.query(AnalysisResult).filter(AnalysisResult.session_id == session_id).first()
    if not analysis:
        # Run on the fly
        try:
            res = SessionAnalyzerService.analyze_session(db, session_id)
            return {
                "session_id": session_id,
                "reasons": res["explanation"],
                "recommendation": res["recommendation"],
                "risk_score": res["risk_score"],
                "risk_level": res["risk_level"]
            }
        except ValueError as e:
            raise HTTPException(status_code=404, detail=str(e))

    sess = db.query(SessionModel).filter(SessionModel.id == session_id).first()
    return {
        "session_id": session_id,
        "reasons": analysis.explanation or [],
        "recommendation": analysis.recommendation or {},
        "risk_score": sess.risk_score if sess else 0.0,
        "risk_level": sess.risk_level if sess else "LOW"
    }

@router.get("/counterfactual/{session_id}", response_model=Dict[str, Any])
def get_counterfactual(session_id: str, db: Session = Depends(get_db)):
    analysis = db.query(AnalysisResult).filter(AnalysisResult.session_id == session_id).first()
    if not analysis:
        try:
            res = SessionAnalyzerService.analyze_session(db, session_id)
            return res["counterfactual"]
        except ValueError as e:
            raise HTTPException(status_code=404, detail=str(e))

    return analysis.counterfactual_result or {}

