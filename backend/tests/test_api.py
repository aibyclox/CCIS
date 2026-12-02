import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_api_root():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "OPERATIONAL"

def test_api_users():
    response = client.get("/api/users")
    assert response.status_code == 200
    users = response.json()
    assert len(users) >= 6

    # Test single user behavior
    res_dna = client.get("/api/users/USER001/behavior")
    assert res_dna.status_code == 200
    dna = res_dna.json()
    assert "common_applications" in dna
    assert "common_sequences" in dna

def test_api_sessions():
    response = client.get("/api/sessions")
    assert response.status_code == 200
    sessions = response.json()
    assert len(sessions) > 0

    first_sess_id = sessions[0]["id"]
    res_single = client.get(f"/api/sessions/{first_sess_id}")
    assert res_single.status_code == 200
    data = res_single.json()
    assert "events" in data

def test_api_dashboard_summary():
    response = client.get("/api/dashboard/summary")
    assert response.status_code == 200
    data = response.json()
    assert "cards" in data
    assert "risk_distribution" in data
    assert "risk_trend" in data

def test_api_evaluation():
    response = client.get("/api/evaluation")
    assert response.status_code == 200
    data = response.json()
    assert "model_comparison" in data
    assert "ablation_study" in data
    assert "proposed_model_metrics" in data
    assert len(data["model_comparison"]) == 4

