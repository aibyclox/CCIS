from typing import Dict, Any, List
from datetime import datetime
from sqlalchemy.orm import Session as DBSession
from app.database.models import User, Session as SessionModel, Event, BehavioralProfile, AnalysisResult
from app.simulation.normal_behavior import USER_ARCHETYPES
from app.ml.anomaly_detector import baseline_detector
from app.ml.sequence_model import sequence_model
from app.ml.contradiction_engine import contradiction_engine
from app.ml.hypothesis_engine import hypothesis_engine
from app.ml.counterfactual import counterfactual_engine
from app.ml.risk_engine import risk_engine
from app.services.recommendation import DefensiveRecommendationService

class SessionAnalyzerService:
    @staticmethod
    def analyze_session(db: DBSession, session_id: str) -> Dict[str, Any]:
        """
        Executes the complete CCIS cognitive analysis pipeline on a session.
        Flow:
        Events -> Baseline -> Sequence LSTM -> Contradiction Engine -> Hypothesis -> Counterfactual -> Risk -> Recommendation
        """
        session = db.query(SessionModel).filter(SessionModel.id == session_id).first()
        if not session:
            raise ValueError(f"Session '{session_id}' not found.")

        user = db.query(User).filter(User.id == session.user_id).first()
        if not user:
            raise ValueError(f"User '{session.user_id}' not found.")

        # Get profile
        profile = db.query(BehavioralProfile).filter(BehavioralProfile.user_id == user.id).first()
        profile_data = {
            "common_applications": profile.common_applications if profile else {},
            "common_resources": profile.common_resources if profile else {},
            "common_actions": profile.common_actions if profile else {},
            "common_sequences": profile.common_sequences if profile else []
        }

        archetype = USER_ARCHETYPES.get(user.id, USER_ARCHETYPES["USER001"])

        # Fetch events ordered by timestamp
        db_events = db.query(Event).filter(Event.session_id == session_id).order_by(Event.timestamp.asc()).all()
        events_dicts = [
            {
                "id": e.id,
                "action": e.action,
                "application": e.application,
                "resource": e.resource,
                "device": e.device,
                "location_category": e.location_category,
                "privilege_level": e.privilege_level,
                "data_volume": e.data_volume,
                "event_risk": e.event_risk,
                "timestamp": e.timestamp
            }
            for e in db_events
        ]

        # 1. Baseline Isolation Forest
        baseline_res = baseline_detector.score_session(
            events_dicts,
            user_start=user.typical_login_start,
            user_end=user.typical_login_end
        )
        anomaly_score = baseline_res["normalized_score"]

        # 2. Sequence Analysis (LSTM)
        seq_res = sequence_model.score_sequence(events_dicts)
        sequence_score = seq_res["sequence_score"]

        # 3. Behavioral Contradiction Engine
        contra_res = contradiction_engine.evaluate_contradiction(events_dicts, profile_data, archetype)
        contradiction_score = contra_res["contradiction_score"]
        deviations = contra_res["deviations"]

        # 4. Attack Hypothesis Engine
        hypo_res = hypothesis_engine.evaluate_hypotheses(
            deviations=deviations,
            contradiction_score=contradiction_score,
            events=events_dicts,
            authentication_status=session.authentication_status
        )

        # 5. Counterfactual Reasoning Engine
        cf_res = counterfactual_engine.generate_counterfactual_explanation(
            events=events_dicts,
            profile_data=profile_data,
            user_archetype=archetype,
            original_contradiction_score=contradiction_score
        )

        # 6. Weighted Risk Engine
        risk_res = risk_engine.calculate_overall_risk(
            anomaly_score=anomaly_score,
            sequence_score=sequence_score,
            contradiction_score=contradiction_score,
            events=events_dicts,
            top_hypothesis=hypo_res["top_hypothesis"],
            hypothesis_confidence=hypo_res["confidence"]
        )

        # 7. Explainable Reasons & Defensive Recommendation
        reasons = DefensiveRecommendationService.generate_explanations(
            deviations=deviations,
            risk_score=risk_res["risk_score"],
            events=events_dicts,
            user_archetype=archetype
        )
        rec = DefensiveRecommendationService.generate_recommendation(
            risk_score=risk_res["risk_score"],
            risk_level=risk_res["risk_level"]
        )

        # Update Session in DB
        session.anomaly_score = anomaly_score
        session.contradiction_score = contradiction_score
        session.behavioral_score = contradiction_score
        session.risk_score = risk_res["risk_score"]
        session.risk_level = risk_res["risk_level"]
        session.hypothesis = hypo_res["top_hypothesis"]
        session.confidence = hypo_res["confidence"]

        # Update or create AnalysisResult
        analysis = db.query(AnalysisResult).filter(AnalysisResult.session_id == session_id).first()
        if not analysis:
            analysis = AnalysisResult(session_id=session_id)
            db.add(analysis)

        analysis.sequence_score = sequence_score
        analysis.application_deviation = deviations["app"]
        analysis.resource_deviation = deviations["resource"]
        analysis.action_deviation = deviations["action"]
        analysis.temporal_deviation = deviations["temporal"]
        analysis.privilege_deviation = deviations["privilege"]
        analysis.context_deviation = deviations["context"]
        analysis.contradiction_score = contradiction_score
        analysis.hypothesis_probabilities = hypo_res["probabilities"]
        analysis.counterfactual_result = cf_res
        analysis.recommendation = rec
        analysis.explanation = reasons

        db.commit()
        db.refresh(session)
        db.refresh(analysis)

        return {
            "session_id": session_id,
            "user_id": user.id,
            "username": user.username,
            "user_role": user.role,
            "authentication_status": session.authentication_status,
            "risk_score": risk_res["risk_score"],
            "risk_level": risk_res["risk_level"],
            "risk_color": risk_res["color"],
            "factor_breakdown": risk_res["factor_breakdown"],
            "contradiction_score": contradiction_score,
            "contradiction_badge": contra_res["badge"],
            "deviations": deviations,
            "anomaly_score": anomaly_score,
            "sequence_score": sequence_score,
            "hypothesis": hypo_res["top_hypothesis"],
            "confidence": hypo_res["confidence"],
            "hypothesis_probabilities": hypo_res["probabilities"],
            "counterfactual": cf_res,
            "recommendation": rec,
            "explanation": reasons,
            "events_count": len(events_dicts),
            "events": events_dicts
        }

