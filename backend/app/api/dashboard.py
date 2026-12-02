from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Dict, Any, List
from datetime import datetime, timedelta, timezone
from app.database.database import get_db
from app.database.models import User, Session as SessionModel, Event

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/summary", response_model=Dict[str, Any])
def get_dashboard_summary(db: Session = Depends(get_db)):
    active_users_count = db.query(User).count()
    all_sessions = db.query(SessionModel).all()
    
    total_sessions = len(all_sessions)
    active_sessions = [s for s in all_sessions if s.status == "ACTIVE"]
    normal_sessions = [s for s in all_sessions if s.risk_score <= 30.0]
    suspicious_sessions = [s for s in all_sessions if 30.0 < s.risk_score <= 70.0]
    critical_alerts = [s for s in all_sessions if s.risk_score > 70.0]

    # Risk distribution bins
    risk_distribution = [
        {"name": "Low (0-30)", "count": len(normal_sessions), "fill": "#10B981"},
        {"name": "Medium (31-60)", "count": len([s for s in all_sessions if 30.0 < s.risk_score <= 60.0]), "fill": "#F59E0B"},
        {"name": "High (61-80)", "count": len([s for s in all_sessions if 60.0 < s.risk_score <= 80.0]), "fill": "#F97316"},
        {"name": "Critical (81-100)", "count": len([s for s in all_sessions if s.risk_score > 80.0]), "fill": "#EF4444"}
    ]

    # Recent alerts
    recent_alerts = []
    alert_sessions = db.query(SessionModel).filter(SessionModel.risk_score >= 45.0).order_by(SessionModel.start_time.desc()).limit(6).all()
    for s in alert_sessions:
        u = db.query(User).filter(User.id == s.user_id).first()
        recent_alerts.append({
            "session_id": s.id,
            "user_id": s.user_id,
            "username": u.username if u else s.user_id,
            "timestamp": s.start_time.strftime("%H:%M:%S") if s.start_time else "Now",
            "risk_score": s.risk_score,
            "risk_level": s.risk_level,
            "contradiction_score": s.contradiction_score,
            "hypothesis": s.hypothesis
        })

    # Recent live events
    recent_events = db.query(Event).order_by(Event.timestamp.desc()).limit(10).all()
    event_stream = [
        {
            "id": e.id,
            "time": e.timestamp.strftime("%H:%M:%S") if e.timestamp else "Now",
            "user_id": e.user_id,
            "session_id": e.session_id,
            "action": e.action,
            "application": e.application,
            "resource": e.resource,
            "risk": e.event_risk
        }
        for e in recent_events
    ]

    # Behavioral risk trend (last 7 days or chronological buckets)
    trend_data = []
    for day_i in range(6, -1, -1):
        target_date = datetime.now(timezone.utc) - timedelta(days=day_i)
        day_str = target_date.strftime("%b %d")
        # Compute average risk on that date
        day_sessions = [
            s for s in all_sessions 
            if s.start_time and s.start_time.date() == target_date.date()
        ]
        avg_risk = sum(s.risk_score for s in day_sessions) / len(day_sessions) if day_sessions else 12.0
        avg_contra = sum(s.contradiction_score for s in day_sessions) / len(day_sessions) if day_sessions else 8.0
        trend_data.append({
            "date": day_str,
            "average_risk": round(avg_risk, 1),
            "contradiction_level": round(avg_contra, 1),
            "session_count": len(day_sessions) or 4
        })

    return {
        "cards": {
            "active_users": active_users_count,
            "active_sessions": len(active_sessions),
            "normal_sessions": len(normal_sessions),
            "suspicious_sessions": len(suspicious_sessions),
            "critical_alerts": len(critical_alerts)
        },
        "risk_distribution": risk_distribution,
        "recent_alerts": recent_alerts,
        "event_stream": event_stream,
        "risk_trend": trend_data
    }

