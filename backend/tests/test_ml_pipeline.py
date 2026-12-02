import pytest
from datetime import datetime
from app.simulation.normal_behavior import generate_normal_session, USER_ARCHETYPES
from app.simulation.suspicious_behavior import generate_compromised_session
from app.ml.anomaly_detector import baseline_detector
from app.ml.sequence_model import sequence_model
from app.ml.contradiction_engine import contradiction_engine
from app.ml.hypothesis_engine import hypothesis_engine
from app.ml.counterfactual import counterfactual_engine
from app.ml.risk_engine import risk_engine

def test_anomaly_detector_baseline():
    normal_events = generate_normal_session("USER001", "TEST-SESS-01")
    score_normal = baseline_detector.score_session(normal_events)
    assert 0.0 <= score_normal["normalized_score"] <= 100.0

    attack_events = generate_compromised_session("USER001", "TEST-SESS-ATTACK")
    score_attack = baseline_detector.score_session(attack_events)
    assert score_attack["normalized_score"] >= score_normal["normalized_score"]

def test_sequence_model_lstm():
    normal_events = generate_normal_session("USER001", "TEST-SESS-SEQ-NORM")
    res_normal = sequence_model.score_sequence(normal_events)
    assert "sequence_score" in res_normal
    assert res_normal["sequence_score"] < 40.0

    attack_events = generate_compromised_session("USER001", "TEST-SESS-SEQ-ATTACK")
    res_attack = sequence_model.score_sequence(attack_events)
    assert res_attack["sequence_score"] > res_normal["sequence_score"]
    assert res_attack["sequence_score"] >= 60.0

def test_contradiction_engine():
    arch = USER_ARCHETYPES["USER001"]
    profile_data = {
        "common_applications": arch["applications"],
        "common_resources": arch["resources"],
        "common_actions": arch["actions"],
        "common_sequences": arch["canonical_sequences"]
    }

    # Normal session contradiction
    norm_events = generate_normal_session("USER001", "TEST-CONTRA-NORM")
    res_norm = contradiction_engine.evaluate_contradiction(norm_events, profile_data, arch)
    assert res_norm["contradiction_score"] <= 30.0
    assert res_norm["classification"] == "NORMAL"

    # Compromised session contradiction
    attack_events = generate_compromised_session("USER001", "TEST-CONTRA-ATTACK")
    res_attack = contradiction_engine.evaluate_contradiction(attack_events, profile_data, arch)
    assert res_attack["contradiction_score"] >= 70.0
    assert res_attack["classification"] in ("HIGH", "CRITICAL")
    assert res_attack["badge"] in ("HIGH_CONTRADICTION", "CONTRADICTORY")

def test_hypothesis_engine():
    norm_events = generate_normal_session("USER001", "TEST-HYP-NORM")
    hyp_norm = hypothesis_engine.evaluate_hypotheses({"temporal": 5.0, "privilege": 0.0}, 12.0, norm_events)
    assert "Legitimate unusual activity" in hyp_norm["top_hypothesis"] or "Legitimate" in hyp_norm["top_hypothesis"]

    attack_events = generate_compromised_session("USER001", "TEST-HYP-ATTACK")
    hyp_attack = hypothesis_engine.evaluate_hypotheses({"temporal": 90.0, "privilege": 95.0, "resource": 95.0}, 88.0, attack_events)
    assert "Compromised authenticated session" == hyp_attack["top_hypothesis"]
    assert hyp_attack["probabilities"]["Compromised authenticated session"] > 60.0

def test_counterfactual_engine():
    arch = USER_ARCHETYPES["USER001"]
    profile_data = {
        "common_applications": arch["applications"],
        "common_resources": arch["resources"],
        "common_actions": arch["actions"],
        "common_sequences": arch["canonical_sequences"]
    }
    attack_events = generate_compromised_session("USER001", "TEST-CF-ATTACK")
    original_contra = 88.0
    cf_res = counterfactual_engine.generate_counterfactual_explanation(attack_events, profile_data, arch, original_contra)

    assert "counterfactual_contradiction" in cf_res
    assert cf_res["counterfactual_contradiction"] < original_contra
    assert cf_res["score_delta"] > 0
    assert len(cf_res["highest_contributing_events"]) > 0

def test_risk_engine():
    res = risk_engine.calculate_overall_risk(
        anomaly_score=15.0,
        sequence_score=10.0,
        contradiction_score=12.0,
        events=[{"resource": "docs/architecture.md"}],
        top_hypothesis="Legitimate unusual activity",
        hypothesis_confidence=0.92
    )
    assert res["risk_level"] == "LOW"
    assert res["risk_score"] <= 30.0

    res_high = risk_engine.calculate_overall_risk(
        anomaly_score=85.0,
        sequence_score=90.0,
        contradiction_score=94.0,
        events=[{"resource": "vault://production/db_credentials"}],
        top_hypothesis="Compromised authenticated session",
        hypothesis_confidence=0.88
    )
    assert res_high["risk_level"] in ("HIGH", "CRITICAL")
    assert res_high["risk_score"] >= 80.0

