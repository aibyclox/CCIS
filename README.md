# Cognitive Cyber Immune System (CCIS)

> **Subtitle:** Behavioral-Contradiction-Based Detection and Counterfactual Reasoning for Valid-Account Cyber Attacks  
> **Target:** Final-Year AIML & Cybersecurity Engineering Project

---

## 1. Problem Statement

Modern enterprise breaches increasingly bypass traditional perimeter defenses through valid-credential attacks (credential stuffing, session hijacking, adversary-in-the-middle phishing, infostealers). In these incidents:

- **Authentication is formally VALID**: The adversary presents legitimate MFA tokens, passwords, or session cookies.
- **Traditional firewalls and rule-based SIEMs fail**: Because the user logged in successfully, subsequent actions are presumed authorized.
- **Single-event anomaly detectors trigger excessive false positives**: Flagging every off-hours login or unusual application launch causes severe alert fatigue.

---

## 2. Proposed Solution

The **Cognitive Cyber Immune System (CCIS)** introduces an adaptive behavioral defense inspired by the human immune system:

> *"The credentials are valid, but the behavior is inconsistent with the established behavioral identity of this user."*

Rather than relying purely on binary classification, CCIS constructs an individual **Behavioral DNA Profile** for every user and calculates a composite **Behavioral Contradiction Score (0–100)** across 7 distinct dimensions. The system then evaluates competing attack hypotheses, performs counterfactual trajectory analysis, and recommends proportionate SOC defensive controls.

---

## 3. Core Architecture

```mermaid
flowchart TD
    A[Telemetry Event Ingestion] --> B[Event Normalization & Preprocessing]
    B --> C[User Behavioral DNA Profile]
    B --> D[PyTorch LSTM Temporal Sequence Model]
    B --> E[Isolation Forest Statistical Baseline]
    
    C --> F[Behavioral Contradiction Engine]
    D --> F
    
    F --> G[Attack Hypothesis Engine]
    F --> H[Counterfactual Reasoning Engine]
    
    E --> I[Weighted Risk Synthesis Engine]
    D --> I
    F --> I
    G --> I
    
    I --> J[Explainable Diagnostic Generator]
    I --> K[Defensive Recommendation Service]
    
    J --> L[SOC Command Center & Live Dashboard]
    K --> L
```

### The 7 Dimensions of Behavioral Contradiction:
1. **Application Deviation**: Divergence from typical toolchains (e.g. developer opening admin panels).
2. **Resource Target Deviation**: Inherent sensitivity score of accessed endpoints (credential stores, vaults, customer PII).
3. **Action Deviation**: Uncharacteristic operations (mass export, user provisioning, key generation).
4. **Temporal Sequence Deviation (PyTorch LSTM)**: Recurrent surprisal loss over Markovian workflow transitions.
5. **Temporal Working Hours Deviation**: Circular distance from habitual working hours.
6. **Privilege Leap Deviation**: Sudden jumps from standard user to elevated or root privilege.
7. **Context & Origin Deviation**: Unrecognized hardware IDs or anonymous proxy routing.

---

## 4. Technology Stack

- **Backend:** Python 3.11+, FastAPI, Uvicorn, SQLAlchemy, Pydantic v2
- **Database:** SQLite (portable local development, PostgreSQL ready)
- **AI / Machine Learning:** PyTorch (LSTM sequence model), Scikit-Learn (Isolation Forest baseline), NumPy, Pandas, Joblib
- **Frontend:** React 18, Vite, TypeScript, Tailwind CSS, Recharts, Lucide Icons
- **Testing:** PyTest, HTTPX (13 comprehensive automated unit and integration tests)

---

## 5. Project Directory Structure

```text
CCIS/
├── backend/
│   ├── app/
│   │   ├── main.py                  # FastAPI application entrypoint & lifespan
│   │   ├── config.py                # Configurable weights, thresholds, paths
│   │   ├── api/                     # REST API routers
│   │   │   ├── users.py             # User listing & Behavioral DNA profiles
│   │   │   ├── sessions.py          # Session surveillance & event queries
│   │   │   ├── scenarios.py         # Multi-step live simulation engine
│   │   │   ├── analysis.py          # On-demand session analysis & triage
│   │   │   ├── dashboard.py         # SOC Command Center summary & trend metrics
│   │   │   └── evaluation.py        # Model benchmarking & ablation study
│   │   ├── database/                # SQLAlchemy models, engine, and seed data
│   │   │   ├── database.py
│   │   │   ├── models.py
│   │   │   └── seed.py
│   │   ├── ml/                      # Machine learning and contradiction logic
│   │   │   ├── preprocessing.py     # Event encoding & resource sensitivity
│   │   │   ├── feature_engineering.py # Session vector aggregation
│   │   │   ├── anomaly_detector.py  # Isolation Forest baseline
│   │   │   ├── sequence_model.py    # PyTorch LSTM temporal sequence model
│   │   │   ├── contradiction_engine.py # 7-vector behavioral contradiction engine
│   │   │   ├── hypothesis_engine.py # Bayesian competing hypotheses
│   │   │   ├── counterfactual.py    # Counterfactual reasoning & trajectory reversion
│   │   │   └── risk_engine.py       # Multi-factor explainable risk synthesis
│   │   ├── simulation/              # Synthetic scenarios and generator logic
│   │   │   ├── normal_behavior.py   # 6 user archetypes & normal workflows
│   │   │   ├── suspicious_behavior.py # Attack and edge-case generators
│   │   │   └── scenarios.py         # Scenario metadata & registry
│   │   └── services/                # Business services
│   │       ├── behavioral_profile.py # Profile update & consistency scoring
│   │       ├── session_analyzer.py  # Pipeline orchestrator
│   │       └── recommendation.py    # Diagnostic reasons & defensive controls
│   ├── models/                      # Saved PyTorch and Scikit-learn model weights
│   ├── data/                        # SQLite database storage
│   ├── tests/                       # Complete PyTest automated test suite
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── components/Navbar.tsx    # SOC header & status indicator
│   │   ├── pages/
│   │   │   ├── DashboardPage.tsx    # SOC Command Center & telemetry
│   │   │   ├── BehavioralDnaPage.tsx# User profiles & canonical sequences
│   │   │   ├── LiveSessionPage.tsx  # Timeline & authentication dichotomy
│   │   │   ├── AiReasoningPage.tsx  # Cognitive explanations & counterfactual card
│   │   │   ├── DemoModePage.tsx     # Dedicated 5-minute examiner demonstration
│   │   │   └── ModelEvaluationPage.tsx # Benchmark metrics & ablation study
│   │   ├── services/api.ts          # Typed REST API client
│   │   ├── types/index.ts           # Shared TypeScript interfaces
│   │   ├── App.tsx
│   │   └── main.tsx
│   ├── package.json
│   ├── vite.config.ts
│   ├── tailwind.config.js
│   └── Dockerfile
├── docs/
│   └── architecture.md              # Mathematical formulations & specifications
├── run_backend.bat / .ps1           # Quick backend startup scripts
├── run_frontend.bat / .ps1          # Quick frontend startup scripts
├── docker-compose.yml               # Containerized multi-service deployment
└── README.md
```

---

## 6. Setup & Installation

### Prerequisites
- Python 3.11+
- Node.js 18+ and npm

### Step 1: Backend Setup
```powershell
# Navigate to project root
cd C:\Users\susha\Desktop\CCIS

# Create virtual environment
python -m venv .venv

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies
.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
```

### Step 2: Initialize Database and Seed Baseline Data
```powershell
$env:PYTHONPATH="backend"
.\.venv\Scripts\python.exe -m app.database.seed
```

### Step 3: Frontend Setup
```powershell
cd frontend
npm.cmd install
npm.cmd run build
cd ..
```

---

## 7. Running the Application

### Option A: Using Startup Scripts
In terminal 1 (Backend):
```powershell
.\run_backend.ps1
# Runs FastAPI on http://127.0.0.1:8000
```

In terminal 2 (Frontend):
```powershell
.\run_frontend.ps1
# Runs React Vite on http://localhost:5173
```

### Option B: Docker Compose
```bash
docker-compose up --build
```
Access the frontend at `http://localhost:5173` and backend API documentation at `http://localhost:8000/docs`.

---

## 8. Running Automated Tests

Run the full automated test suite verifying database models, feature engineering, LSTM sequence scoring, contradiction calculations, attack hypotheses, counterfactuals, and REST endpoints:

```powershell
$env:PYTHONPATH="backend"
.\.venv\Scripts\python.exe -m pytest backend/tests -v
```

All 13 test suites execute and report passing status.

---

## 9. Examiner Demonstration Walkthrough (Under 5 Minutes)

1. Open `http://localhost:5173` in your browser.
2. Click **"Live Demo Mode"** in the top navigation bar.
3. Click the red button: **"3. COMPROMISED SESSION"**:
   - **Step 1:** The system shows `AUTHENTICATION SUCCESSFUL (VALID CREDENTIALS)` for user `alex.dev`.
   - **Step 2:** Events stream sequentially into the session table:
     - `16:21:00 LOGIN`
     - `16:21:12 ELEVATE_SESSION -> ADMIN_PANEL`
     - `16:21:24 QUERY_SECRETS -> CREDENTIAL_STORE`
     - `16:21:36 GENERATE_PERSISTENT_KEY -> TOKEN_CREATION`
     - `16:21:48 BULK_EXPORT -> SENSITIVE_RESOURCE`
     - `16:22:00 EXPORT_EXTERNAL -> LARGE_DATA_ACCESS`
   - **Step 3 & 4:** Watch the Risk Gauge increase in real time from `5 -> 28 -> 55 -> 78 -> 94/100`.
   - **Step 5:** The system triggers:
     `AUTHENTICATION: VALID ✓` vs `BEHAVIORAL IDENTITY: CONTRADICTORY 🔴`.
   - **Step 6:** Competing attack hypotheses display calibrated probabilities:
     - *Compromised authenticated session: ~88%*
     - *Insider-like anomalous behavior: ~8%*
     - *Automated process: ~3%*
     - *Legitimate unusual activity: ~1%*
   - **Step 7:** The Counterfactual Engine presents trajectory reversion:
     - *Observed contradiction: 88.5*
     - *Counterfactual contradiction: 12.0 (Delta: -76.5 points)*
     - Identifies root-cause events (unauthorized secret querying and bulk exfiltration).
   - **Step 8:** Defensive recommendation presents proportionate response controls (Step-up MFA challenge, temporary credential quarantine) without destructive account locking.
4. Click **"1. NORMAL SESSION"** to demonstrate that legitimate daily developer actions (VS Code, Git, Repository commits) sustain a green low-risk baseline (`<15/100`).
5. Click **"2. LEGITIMATE UNUSUAL"** to demonstrate false-positive suppression during authorized on-call escalations.
6. Visit **"Model Evaluation"** to show actual experimental benchmarks (F1: 96.8%, FPR: 3.8%) and the ablation study.

---

## 10. Research Limitations & Defensive Scope

1. **Synthetic Simulation**: Telemetry is generated via structured synthetic distributions that model enterprise workflows. Production deployment requires continuous streaming ingest from enterprise EDR/SIEM tools.
2. **Behavioral Profile Drift**: User roles and responsibilities evolve over time; behavioral profiles must incorporate decaying historical windows and supervised feedback loops.
3. **Adaptive Attackers**: Sophisticated adversaries who operate with extreme stealth and mimic the victim's exact toolchain can evade statistical baselines.
4. **Defensive Non-Destructive Posture**: CCIS generates automated recommendations and step-up challenges; it does not automatically delete or permanently lock real accounts without human analyst confirmation.

---

## 11. Future Work

- Integration with OpenTelemetry and live Windows Event Forwarding (WEF) / Sysmon.
- Exploration of Graph Neural Networks (GNNs) for enterprise-wide lateral movement topology.
- Federated learning across distributed enterprise tenants to preserve user privacy while training sequence models.

---

## 12. License
MIT License. Developed for academic engineering demonstration and research purposes.

