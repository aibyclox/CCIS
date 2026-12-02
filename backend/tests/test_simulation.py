import pytest
from app.database.database import SessionLocal
from app.simulation.scenarios import SCENARIO_DEFINITIONS
from app.api.scenarios import start_simulation, step_simulation, reset_simulation

def test_simulation_scenarios_and_stepping():
    db = SessionLocal()
    try:
        # 1. Start normal scenario
        start_res = start_simulation("scenario_1", db=db)
        sess_id = start_res["session_id"]
        assert start_res["status"] == "INITIALIZED"
        assert start_res["authentication_status"] == "VALID"

        # 2. Step normal scenario
        step_res = step_simulation(sess_id, db=db)
        assert step_res["step_index"] == 1
        assert "analysis" in step_res
        assert step_res["analysis"]["risk_score"] <= 35.0

        # 3. Start compromised scenario
        comp_start = start_simulation("scenario_2", db=db)
        comp_sess_id = comp_start["session_id"]
        assert comp_start["authentication_status"] == "VALID"

        # Step until completion
        while True:
            step_out = step_simulation(comp_sess_id, db=db)
            if step_out.get("is_complete"):
                break
        
        # Verify final risk and contradiction on compromised scenario
        final_analysis = step_out["analysis"]
        assert final_analysis["contradiction_score"] >= 70.0
        assert final_analysis["risk_score"] >= 70.0
        assert final_analysis["risk_level"] in ("HIGH", "CRITICAL")
        assert "Compromised" in final_analysis["hypothesis"]

        # Reset simulation
        reset_res = reset_simulation(db=db)
        assert reset_res["status"] == "SUCCESS"
    finally:
        db.close()

