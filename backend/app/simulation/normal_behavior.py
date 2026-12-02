import random
from datetime import datetime, timedelta, timezone
from typing import Dict, List, Any

USER_ARCHETYPES = {
    "USER001": {
        "username": "alex.dev",
        "role": "Software Engineer",
        "department": "Engineering",
        "typical_login_start": "09:00",
        "typical_login_end": "18:00",
        "risk_baseline": 8.0,
        "device": "DEV-LAPTOP-MAC01",
        "primary_location": "OFFICE_INTERNAL",
        "allowed_privilege": 1,
        "applications": {
            "VS_CODE": 0.35,
            "GIT": 0.25,
            "PROJECT_REPOSITORY": 0.20,
            "DOCUMENTATION": 0.15,
            "TERMINAL": 0.05
        },
        "resources": {
            "src/core/auth.py": 0.30,
            "src/api/routes.py": 0.25,
            "docs/architecture.md": 0.20,
            "git://repo/main": 0.15,
            "docker-compose.yml": 0.10
        },
        "actions": {
            "LOGIN": 0.10,
            "READ_CODE": 0.30,
            "COMMIT_CODE": 0.25,
            "TEST_BUILD": 0.20,
            "REVIEW_DOC": 0.10,
            "LOGOUT": 0.05
        },
        "canonical_sequences": [
            ["LOGIN", "VS_CODE", "GIT", "PROJECT_REPOSITORY", "DOCUMENTATION", "GIT", "LOGOUT"],
            ["LOGIN", "VS_CODE", "PROJECT_REPOSITORY", "GIT", "LOGOUT"],
            ["LOGIN", "DOCUMENTATION", "VS_CODE", "GIT", "PROJECT_REPOSITORY", "LOGOUT"]
        ]
    },
    "USER002": {
        "username": "sarah.hr",
        "role": "HR Specialist",
        "department": "Human Resources",
        "typical_login_start": "08:30",
        "typical_login_end": "17:00",
        "risk_baseline": 12.0,
        "device": "HR-DESKTOP-04",
        "primary_location": "OFFICE_INTERNAL",
        "allowed_privilege": 1,
        "applications": {
            "HR_PORTAL": 0.35,
            "EMAIL": 0.30,
            "EMPLOYEE_DATABASE": 0.20,
            "DOCUMENTS": 0.15
        },
        "resources": {
            "hr/onboarding/2026_cohort.xlsx": 0.35,
            "hr/policies/leave_guidelines.pdf": 0.25,
            "db/employee_records/directory": 0.25,
            "mail/inbox/talent_acquisition": 0.15
        },
        "actions": {
            "LOGIN": 0.10,
            "VIEW_PROFILE": 0.35,
            "UPDATE_RECORD": 0.25,
            "SEND_EMAIL": 0.15,
            "DOWNLOAD_RESUME": 0.10,
            "LOGOUT": 0.05
        },
        "canonical_sequences": [
            ["LOGIN", "HR_PORTAL", "EMPLOYEE_DATABASE", "DOCUMENTS", "EMAIL", "LOGOUT"],
            ["LOGIN", "EMAIL", "HR_PORTAL", "DOCUMENTS", "LOGOUT"]
        ]
    },
    "USER003": {
        "username": "marcus.fin",
        "role": "Financial Analyst",
        "department": "Finance",
        "typical_login_start": "08:00",
        "typical_login_end": "16:30",
        "risk_baseline": 15.0,
        "device": "FIN-WORKSTATION-02",
        "primary_location": "OFFICE_INTERNAL",
        "allowed_privilege": 2,
        "applications": {
            "FINANCE_DASHBOARD": 0.35,
            "REPORTS": 0.25,
            "ACCOUNTING_APP": 0.25,
            "SPREADSHEET_ENGINE": 0.15
        },
        "resources": {
            "finance/q4_budget_forecast.xlsx": 0.35,
            "ledger/ap_ar_reconciliation.csv": 0.30,
            "audit/tax_compliance_2026.pdf": 0.20,
            "reports/monthly_pnl_summary": 0.15
        },
        "actions": {
            "LOGIN": 0.10,
            "VIEW_METRICS": 0.30,
            "RECONCILE_ENTRY": 0.25,
            "RUN_AUDIT_REPORT": 0.20,
            "APPROVE_EXPENSE": 0.10,
            "LOGOUT": 0.05
        },
        "canonical_sequences": [
            ["LOGIN", "FINANCE_DASHBOARD", "ACCOUNTING_APP", "REPORTS", "LOGOUT"],
            ["LOGIN", "FINANCE_DASHBOARD", "REPORTS", "SPREADSHEET_ENGINE", "LOGOUT"]
        ]
    },
    "USER004": {
        "username": "elena.admin",
        "role": "System Administrator",
        "department": "Information Security",
        "typical_login_start": "07:30",
        "typical_login_end": "19:00",
        "risk_baseline": 20.0,
        "device": "SEC-OPS-BASTION",
        "primary_location": "OFFICE_INTERNAL",
        "allowed_privilege": 3,
        "applications": {
            "ADMIN_PANEL": 0.30,
            "SYSTEM_MONITORING": 0.30,
            "USER_MANAGEMENT": 0.20,
            "CLOUD_CONSOLE": 0.15,
            "BASTION_SSH": 0.05
        },
        "resources": {
            "cluster/k8s_node_pool_us_east": 0.30,
            "iam/roles/production_read_only": 0.25,
            "logs/syslog/firewall_appliance": 0.25,
            "dns/zone_records/internal_corp": 0.20
        },
        "actions": {
            "LOGIN": 0.10,
            "INSPECT_METRICS": 0.30,
            "ROTATE_CERTIFICATE": 0.20,
            "REVIEW_ACCESS_LOG": 0.25,
            "PROVISION_RESOURCE": 0.10,
            "LOGOUT": 0.05
        },
        "canonical_sequences": [
            ["LOGIN", "ADMIN_PANEL", "SYSTEM_MONITORING", "USER_MANAGEMENT", "LOGOUT"],
            ["LOGIN", "SYSTEM_MONITORING", "CLOUD_CONSOLE", "LOGOUT"]
        ]
    },
    "USER005": {
        "username": "priya.data",
        "role": "Data Analyst",
        "department": "Analytics",
        "typical_login_start": "09:30",
        "typical_login_end": "18:30",
        "risk_baseline": 10.0,
        "device": "ANALYTICS-LAPTOP-09",
        "primary_location": "OFFICE_INTERNAL",
        "allowed_privilege": 1,
        "applications": {
            "ANALYTICS_DASHBOARD": 0.35,
            "SQL_DATABASE": 0.30,
            "REPORTS": 0.20,
            "JUPYTER_HUB": 0.15
        },
        "resources": {
            "warehouse/analytics/user_retention": 0.35,
            "warehouse/events/clickstream_daily": 0.30,
            "notebooks/cohort_analysis.ipynb": 0.20,
            "bi/dashboards/executive_kpis": 0.15
        },
        "actions": {
            "LOGIN": 0.10,
            "EXECUTE_QUERY": 0.35,
            "EXPORT_AGGREGATE": 0.25,
            "VIEW_VISUALIZATION": 0.20,
            "LOGOUT": 0.10
        },
        "canonical_sequences": [
            ["LOGIN", "ANALYTICS_DASHBOARD", "SQL_DATABASE", "REPORTS", "LOGOUT"],
            ["LOGIN", "SQL_DATABASE", "JUPYTER_HUB", "REPORTS", "LOGOUT"]
        ]
    },
    "USER006": {
        "username": "david.pm",
        "role": "Product Manager",
        "department": "Product",
        "typical_login_start": "09:00",
        "typical_login_end": "17:30",
        "risk_baseline": 9.0,
        "device": "PM-MACBOOK-AIR",
        "primary_location": "OFFICE_INTERNAL",
        "allowed_privilege": 1,
        "applications": {
            "DASHBOARD": 0.35,
            "PROJECT_MANAGEMENT": 0.30,
            "REPORTS": 0.20,
            "EMAIL": 0.15
        },
        "resources": {
            "jira/projects/ccis_v1/roadmap": 0.35,
            "confluence/specs/prs_q4_feature": 0.30,
            "analytics/dashboards/active_users": 0.20,
            "mail/threads/customer_feedback": 0.15
        },
        "actions": {
            "LOGIN": 0.10,
            "VIEW_TICKET": 0.35,
            "UPDATE_ROADMAP": 0.25,
            "ADD_COMMENT": 0.20,
            "LOGOUT": 0.10
        },
        "canonical_sequences": [
            ["LOGIN", "DASHBOARD", "PROJECT_MANAGEMENT", "REPORTS", "EMAIL", "LOGOUT"],
            ["LOGIN", "PROJECT_MANAGEMENT", "DASHBOARD", "LOGOUT"]
        ]
    }
}

def generate_normal_session(user_id: str, session_id: str, base_time: datetime = None) -> List[Dict[str, Any]]:
    """Generates a realistic normal sequence of events conforming to user's archetype."""
    archetype = USER_ARCHETYPES.get(user_id)
    if not archetype:
        raise ValueError(f"Unknown user {user_id}")

    if base_time is None:
        start_hour = int(archetype["typical_login_start"].split(":")[0])
        base_time = datetime.now(timezone.utc).replace(hour=start_hour, minute=random.randint(5, 25), second=0, microsecond=0)

    # Pick a canonical sequence or sample probabilistically
    seq_template = random.choice(archetype["canonical_sequences"])
    events = []
    current_time = base_time

    for step_idx, app_or_action in enumerate(seq_template):
        current_time += timedelta(seconds=random.randint(30, 180))
        
        # Map step to application and action
        if app_or_action == "LOGIN":
            app = list(archetype["applications"].keys())[0]
            act = "LOGIN"
            res = "auth://session/token"
            risk = 2.0
            data_vol = 0.05
        elif app_or_action == "LOGOUT":
            app = list(archetype["applications"].keys())[0]
            act = "LOGOUT"
            res = "auth://session/close"
            risk = 1.0
            data_vol = 0.01
        else:
            app = app_or_action
            # sample action from user's distribution
            act_choices = list(archetype["actions"].keys())
            act_weights = list(archetype["actions"].values())
            act = random.choices(act_choices, weights=act_weights, k=1)[0]
            if act in ("LOGIN", "LOGOUT"):
                act = "ACCESS_RESOURCE"
            
            # sample resource
            res_choices = list(archetype["resources"].keys())
            res_weights = list(archetype["resources"].values())
            res = random.choices(res_choices, weights=res_weights, k=1)[0]
            risk = random.uniform(3.0, 15.0)
            data_vol = round(random.uniform(0.5, 25.0), 2)

        event = {
            "user_id": user_id,
            "session_id": session_id,
            "timestamp": current_time,
            "action": act,
            "application": app,
            "resource": res,
            "device": archetype["device"],
            "location_category": archetype["primary_location"],
            "privilege_level": archetype["allowed_privilege"],
            "data_volume": data_vol,
            "event_risk": round(risk, 2)
        }
        events.append(event)

    return events

