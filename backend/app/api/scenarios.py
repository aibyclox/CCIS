from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from datetime import datetime, timezone
from typing import Dict, List, Any
import uuid

from app.database.database import get_db
from app.database.models import Session as SessionModel, Event, User, AnalysisResult
from app.simulation.scenarios import SCENARIO_DEFINITIONS, get_scenario_metadata
from app.services.session_analyzer import SessionAnalyzerService

router = APIRouter(prefix="/simulation", tags=["Simulation"])

# In-memory tracking of currently advancing multi-step live simulations
ACTIVE_SIMULATION_STEPS: Dict[str, Dict[str, Any]] = {}

@router.get("/scenarios", response_model=List[Dict[str, Any]])
def list_scenarios():
    return get_scenario_metadata()

@router.post("/start", response_model=Dict[str, Any])
def start_simulation(
    scenario_id: str = Body(..., embed=True),
    db: Session = Depends(get_db)
):
    lookup_id = scenario_id.lower().strip()
    sc = SCENARIO_DEFINITIONS.get(lookup_id) or SCENARIO_DEFINITIONS.get(scenario_id)
    if not sc:
        # Fallback to scenario_2 if unrecognized
        sc = SCENARIO_DEFINITIONS.get("scenario_2", list(SCENARIO_DEFINITIONS.values())[0])

    user = db.query(User).filter(User.id == sc["user_id"]).first()
    if not user:
        raise HTTPException(status_code=404, detail=f"User '{sc['user_id']}' not found.")

    session_id = f"SIM-{scenario_id.upper()}-{uuid.uuid4().hex[:6]}"
    now = datetime.now(timezone.utc)

    # Pre-generate the full synthetic event list for this scenario
    full_events = sc["generator"](sc["user_id"], session_id, base_time=now)

    # Create new active session in DB
    new_sess = SessionModel(
        id=session_id,
        user_id=sc["user_id"],
        start_time=now,
        authentication_status=sc["authentication_status"],
        behavioral_score=0.0,
        contradiction_score=0.0,
        anomaly_score=0.0,
        risk_score=5.0,
        risk_level="LOW",
        hypothesis="Authenticating session",
        confidence=0.95,
        status="ACTIVE"
    )
    db.add(new_sess)
    db.commit()

    # Store in memory for step-by-step dispatch
    ACTIVE_SIMULATION_STEPS[session_id] = {
        "scenario_id": scenario_id,
        "full_events": full_events,
        "current_index": 0,
        "total_events": len(full_events)
    }

    return {
        "session_id": session_id,
        "scenario_id": scenario_id,
        "scenario_name": sc["name"],
        "user_id": sc["user_id"],
        "username": user.username,
        "authentication_status": sc["authentication_status"],
        "total_events": len(full_events),
        "status": "INITIALIZED",
        "message": f"Simulation session {session_id} initialized with valid authentication."
    }

@router.post("/step", response_model=Dict[str, Any])
def step_simulation(
    session_id: str = Body(..., embed=True),
    db: Session = Depends(get_db)
):
    """
    Emits the next single event in the session, executes the cognitive analysis pipeline,
    and returns updated risk, contradiction, and hypotheses in real time.
    """
    sim_state = ACTIVE_SIMULATION_STEPS.get(session_id)
    if not sim_state:
        raise HTTPException(status_code=404, detail=f"No active stepped simulation found for session {session_id}.")

    curr_idx = sim_state["current_index"]
    full_events = sim_state["full_events"]

    if curr_idx >= len(full_events):
        return {
            "session_id": session_id,
            "is_complete": True,
            "message": "All scenario events have already been dispatched."
        }

    # Add next event to DB
    evt_data = full_events[curr_idx]
    db_evt = Event(
        user_id=evt_data["user_id"],
        session_id=session_id,
        timestamp=evt_data["timestamp"],
        action=evt_data["action"],
        application=evt_data["application"],
        resource=evt_data["resource"],
        device=evt_data["device"],
        location_category=evt_data["location_category"],
        privilege_level=evt_data["privilege_level"],
        data_volume=evt_data["data_volume"],
        event_risk=evt_data["event_risk"]
    )
    db.add(db_evt)
    db.commit()

    sim_state["current_index"] += 1
    is_last = sim_state["current_index"] >= len(full_events)

    if is_last:
        sess = db.query(SessionModel).filter(SessionModel.id == session_id).first()
        if sess:
            sess.status = "COMPLETED"
            sess.end_time = datetime.now(timezone.utc)
            db.commit()

    # Run cognitive analysis pipeline on current events
    analysis_result = SessionAnalyzerService.analyze_session(db, session_id)

    return {
        "session_id": session_id,
        "step_index": sim_state["current_index"],
        "total_steps": len(full_events),
        "is_complete": is_last,
        "emitted_event": evt_data,
        "analysis": analysis_result
    }

@router.post("/run_all", response_model=Dict[str, Any])
def run_all_simulation(
    scenario_id: str = Body(..., embed=True),
    db: Session = Depends(get_db)
):
    """Executes a full scenario at once and returns the complete final analysis."""
    start_resp = start_simulation(scenario_id=scenario_id, db=db)
    session_id = start_resp["session_id"]
    sim_state = ACTIVE_SIMULATION_STEPS[session_id]

    for evt_data in sim_state["full_events"]:
        db_evt = Event(
            user_id=evt_data["user_id"],
            session_id=session_id,
            timestamp=evt_data["timestamp"],
            action=evt_data["action"],
            application=evt_data["application"],
            resource=evt_data["resource"],
            device=evt_data["device"],
            location_category=evt_data["location_category"],
            privilege_level=evt_data["privilege_level"],
            data_volume=evt_data["data_volume"],
            event_risk=evt_data["event_risk"]
        )
        db.add(db_evt)
    db.commit()

    sess = db.query(SessionModel).filter(SessionModel.id == session_id).first()
    if sess:
        sess.status = "COMPLETED"
        sess.end_time = datetime.utcnow()
        db.commit()

    analysis = SessionAnalyzerService.analyze_session(db, session_id)
    ACTIVE_SIMULATION_STEPS.pop(session_id, None)

    return {
        "session_id": session_id,
        "scenario_id": scenario_id,
        "analysis": analysis
    }

@router.post("/reset", response_model=Dict[str, Any])
def reset_simulation(db: Session = Depends(get_db)):
    """Cleans up SIM- sessions and restores clean demonstration state."""
    ACTIVE_SIMULATION_STEPS.clear()
    sim_sessions = db.query(SessionModel).filter(SessionModel.id.like("SIM-%")).all()
    count = len(sim_sessions)
    for s in sim_sessions:
        db.delete(s)
    db.commit()

    return {
        "status": "SUCCESS",
        "cleared_sessions": count,
        "message": f"Cleared {count} simulated sessions. Demonstration environment is reset."
    }

