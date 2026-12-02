# CCIS — IDE DEVELOPMENT INSTRUCTIONS

You are developing a serious final-year AIML + Cybersecurity research project.

Project name:

**Cognitive Cyber Immune System (CCIS)**

Your job is to build a working, maintainable, demonstrable system — not a prototype consisting of static screens.

---

## 1. GENERAL DEVELOPMENT RULE

Before changing anything:

1. Inspect the existing project.
2. Understand the current architecture.
3. Identify existing frontend/backend components.
4. Reuse working code whenever possible.
5. Do not delete functional code without a clear reason.
6. Do not rewrite the entire project unnecessarily.
7. Make changes incrementally.
8. After every major change, test the application.

Always prefer:

**Small working implementation → test → integrate → improve**

over:

**Generate entire project → hope it works.**

---

# 2. SOURCE OF TRUTH

The project specification provided in the master prompt is the source of truth.

Do not introduce unrelated features simply because they are technically interesting.

The core system must remain focused on:

**Behavioral profiling**
→ **Temporal sequence analysis**
→ **Behavioral contradiction**
→ **Attack hypotheses**
→ **Counterfactual reasoning**
→ **Risk assessment**
→ **Explainable defensive recommendation**

---

# 3. NO FAKE FUNCTIONALITY

This is extremely important.

Do NOT create:

- fake ML predictions
- fake API responses
- fake charts
- fake database values
- fake buttons
- fake model metrics
- hardcoded "94% attack" results
- simulated loading screens pretending to perform computation

If something is not implemented yet, clearly mark it as:

**Not implemented**

rather than pretending it works.

Demo scenarios may use deterministic synthetic data, but the processing pipeline must actually calculate the results.

---

# 4. UI AND BACKEND MUST BE CONNECTED

Every important dashboard value must originate from the actual backend.

Preferred flow:

```text
Database
   ↓
Backend Service
   ↓
ML / Analysis Engine
   ↓
API
   ↓
Frontend
   ↓
Visualization
```

Do not duplicate business logic in the frontend.

The frontend should display results returned by the backend.

---

# 5. AI/ML RULES

The AI component is central to this project.

Do not reduce the project to a simple:

```text
Input → RandomForest → Attack/Normal
```

The system must preserve the behavioral reasoning architecture.

Use actual:

- feature engineering
- behavioral profiling
- anomaly detection
- sequence analysis
- contradiction scoring
- risk calculation

If an advanced model is not ready, build a transparent baseline first.

For example:

```text
Version 1:
Isolation Forest

Version 2:
Sequence model

Version 3:
Sequence + Contradiction Engine

Version 4:
Full CCIS
```

Never fabricate model performance.

---

# 6. SYNTHETIC DATA RULE

The project must use completely safe synthetic data.

Never access:

- real passwords
- real credentials
- real private files
- real user accounts
- real authentication systems

Synthetic users should look realistic enough for demonstration.

Example:

```text
USER001
Role: Developer

USER002
Role: HR

USER003
Role: Finance

USER004
Role: Administrator
```

---

# 7. CYBERSECURITY SAFETY

This is a defensive research project.

Do NOT implement:

- credential stealing
- password cracking
- malware
- ransomware
- persistence mechanisms
- privilege exploitation
- real account takeover
- unauthorized scanning
- destructive commands
- real-world exploitation

All attacks must be represented as:

**synthetic behavioral scenarios.**

Example:

```text
LOGIN
→ ADMIN PANEL
→ CREDENTIAL STORE
→ TOKEN CREATION
→ SENSITIVE DATA
```

This represents suspicious behavior without performing an actual attack.

---

# 8. BEHAVIORAL PROFILE RULE

The system should learn what is normal for each user.

Do not create one global behavior profile.

Profiles must be user-specific.

For example:

```text
USER001

Normal:
VS Code
Git
Project Repository
Documentation
```

while:

```text
USER004

Normal:
Admin Panel
System Monitoring
User Management
```

The same action may therefore have different risk depending on the user.

This distinction is essential.

---

# 9. CONTEXT MATTERS

Do not flag every unusual action as an attack.

Example:

A developer accessing an admin panel once should be suspicious.

But if the developer's role and current authorized task explain the activity, the system should allow the risk assessment to remain uncertain rather than automatically declaring an attack.

Use:

```text
Unusual ≠ Automatically Malicious
```

The system should communicate confidence and uncertainty.

---

# 10. BEHAVIORAL CONTRADICTION ENGINE

This is the most important project component.

Always distinguish:

### Authentication identity

```text
Who successfully logged in?
```

from:

### Behavioral identity

```text
Does this session behave like the normal user?
```

The dashboard must be capable of showing:

```text
Authentication:
VALID ✓

Behavioral Identity:
CONTRADICTORY 🔴
```

This should be a major visual element.

---

# 11. RISK SCORE

Risk must be explainable.

Do not produce:

```text
Risk = 94%
```

without showing why.

Show contributing factors such as:

```text
Sequence deviation       91
Resource deviation       87
Application deviation    82
Temporal deviation       61
Privilege deviation      94
```

Then calculate the overall score.

The weights should be configurable.

---

# 12. ATTACK HYPOTHESIS ENGINE

Do not call every anomaly an attack.

Use competing hypotheses.

Minimum:

```text
Legitimate unusual activity
Compromised authenticated session
Automated process
Other anomalous behavior
```

Example:

```text
Legitimate unusual activity      12%
Compromised session              81%
Automated process                 7%
```

The UI should explain that these are **model-generated hypotheses**, not guaranteed forensic conclusions.

---

# 13. COUNTERFACTUAL ENGINE

The counterfactual component must answer:

> "What would have to change for this session to look normal?"

Example:

```text
Observed:

LOGIN
→ ADMIN
→ CREDENTIAL STORE
→ TOKEN CREATION
→ DATA ACCESS
```

Counterfactual:

```text
LOGIN
→ VS CODE
→ GIT
→ PROJECT
→ DOCUMENTATION
```

Show:

```text
Original contradiction: 93

Counterfactual contradiction: 14
```

Also identify the events that caused the largest change.

---

# 14. LIVE DEMO REQUIREMENT

The application must support a live demonstration.

The examiner should be able to see events appearing one by one.

Example:

```text
16:21:01 LOGIN
16:21:03 ADMIN PANEL
16:21:05 CREDENTIAL STORE
16:21:08 TOKEN CREATION
16:21:12 SENSITIVE DATA
```

Risk should update as the session progresses.

Example:

```text
10
 ↓
24
 ↓
47
 ↓
72
 ↓
94
```

This should be calculated dynamically.

---

# 15. DEMO SCENARIOS

Always maintain these three scenarios.

### NORMAL

```text
LOGIN
→ VS CODE
→ GIT
→ PROJECT
→ DOCUMENTATION
```

Expected:

🟢 Low risk

---

### COMPROMISED SESSION

```text
LOGIN
→ ADMIN PANEL
→ CREDENTIAL STORE
→ TOKEN CREATION
→ SENSITIVE DATA
```

Expected:

🔴 High/Critical risk

Authentication remains:

**VALID**

---

### LEGITIMATE UNUSUAL ACTIVITY

```text
LOGIN
→ ADMIN PANEL
→ PROJECT
→ DOCUMENTATION
```

Expected:

🟡 Suspicious/uncertain

This demonstrates false-positive handling.

---

# 16. FRONTEND DESIGN

Use a professional Security Operations Center style.

Prefer:

- dark interface
- clean cards
- clear typography
- minimal animations
- readable charts
- consistent spacing
- responsive layout

Avoid:

- excessive neon effects
- unnecessary animations
- gaming-style interfaces
- clutter
- huge decorative graphics

The UI should look like a serious cybersecurity research dashboard.

---

# 17. COLOR SEMANTICS

Use consistent risk colors:

```text
GREEN   = LOW
YELLOW  = MEDIUM
ORANGE  = HIGH
RED     = CRITICAL
```

Do not randomly change colors between pages.

---

# 18. DASHBOARD PRIORITY

The first screen should immediately communicate:

```text
How many users?
How many active sessions?
How many suspicious sessions?
How many critical alerts?
What is happening right now?
```

The examiner should understand the system within 10 seconds.

---

# 19. IMPORTANT PAGES

Maintain these pages:

### Dashboard

Overall security status.

### Behavioral DNA

User-specific behavioral profiles.

### Live Session

Real-time session analysis.

### AI Reasoning

Detailed reasoning and hypotheses.

### Counterfactual

"What would make this normal?"

### Evaluation

Actual model performance.

### Demo

One-click demonstration scenarios.

---

# 20. API DESIGN

Use clean REST APIs.

Do not expose internal implementation unnecessarily.

Use structured response objects.

Example:

```json
{
  "session_id": "S001",
  "authentication": "VALID",
  "behavioral_identity": "CONTRADICTORY",
  "anomaly_score": 87,
  "contradiction_score": 93,
  "risk_score": 94,
  "risk_level": "CRITICAL",
  "hypothesis": "COMPROMISED_SESSION"
}
```

Use consistent schemas.

---

# 21. DATABASE RULES

Do not store everything as unstructured JSON if a relational structure is appropriate.

Use proper models for:

- users
- events
- sessions
- behavioral profiles
- analysis results

Use timestamps consistently.

Use foreign keys.

---

# 22. MODEL TRAINING

Separate:

### Training

from:

### Inference

Do not train the model every time the dashboard opens.

Save trained models.

Load them during inference.

Provide clear scripts such as:

```text
train_models.py
generate_dataset.py
evaluate_models.py
```

---

# 23. REPRODUCIBILITY

Use random seeds where appropriate.

The same demo should produce approximately the same result each time.

Document:

- dataset generation
- training process
- model parameters
- evaluation method

---

# 24. PERFORMANCE

The demo should feel responsive.

Avoid unnecessarily expensive model operations for every UI refresh.

Use:

- cached models
- efficient queries
- reasonable synthetic dataset sizes
- background processing where appropriate

---

# 25. ERROR HANDLING

Never allow an exception to crash the entire dashboard.

Handle:

- missing users
- missing sessions
- invalid IDs
- unavailable model
- database errors
- API failures
- empty datasets

Show user-friendly errors.

---

# 26. LOGGING

Create useful backend logs.

Example:

```text
INFO  Behavioral profile loaded
INFO  Session analysis started
INFO  Contradiction engine completed
WARNING High-risk session detected
INFO  Counterfactual analysis completed
```

Do not log passwords or secrets.

---

# 27. TESTING RULE

After implementing each major module:

Run tests.

At minimum test:

```text
Database
↓
Data generation
↓
Feature engineering
↓
Behavioral profile
↓
Anomaly model
↓
Contradiction engine
↓
Risk engine
↓
Hypothesis engine
↓
Counterfactual engine
↓
API
↓
Frontend integration
```

Do not move forward while basic tests are failing.

---

# 28. GIT / VERSION CONTROL

Make logical commits where possible.

Suggested milestones:

```text
initial architecture
database implementation
synthetic data pipeline
behavioral profiling
baseline anomaly model
sequence model
contradiction engine
risk engine
counterfactual engine
API integration
dashboard
demo mode
evaluation
testing
documentation
```

Do not commit secrets or local environment files.

---

# 29. DOCUMENTATION

Every major module should have a short explanation.

Especially:

```text
Behavioral DNA
Contradiction Engine
Sequence Model
Hypothesis Engine
Counterfactual Engine
Risk Engine
```

A future developer should understand the architecture without reading every line.

---

# 30. DO NOT OVERENGINEER

This is a final-year project.

Prioritize:

1. Working functionality
2. Correct AI/ML pipeline
3. Explainability
4. Strong demonstration
5. Good UI
6. Testing
7. Documentation

Do NOT add unnecessary microservices, Kubernetes, complex cloud infrastructure, or enterprise-level deployment unless specifically required.

---

# 31. IMPLEMENTATION BEHAVIOR

When I ask you to implement something:

1. Inspect related files first.
2. Explain briefly what you are changing.
3. Make the change.
4. Run appropriate tests.
5. Fix errors.
6. Verify the result.
7. Tell me exactly what changed.

Do not respond with only theoretical code suggestions when implementation is requested.

---

# 32. WHEN SOMETHING IS UNCLEAR

Do not randomly invent architecture.

First inspect:

- existing files
- configuration
- dependencies
- database
- API structure
- frontend structure

Then choose the least disruptive solution.

If a decision significantly affects the architecture, explain the decision before implementing it.

---

# 33. WHEN AN ERROR OCCURS

Do not hide the error.

Follow:

```text
Read error
↓
Identify root cause
↓
Fix root cause
↓
Run test
↓
Check for regression
```

Do not repeatedly patch symptoms.

---

# 34. FINAL QUALITY STANDARD

Before declaring the project complete, verify:

[ ] Backend starts successfully

[ ] Frontend starts successfully

[ ] Database initializes

[ ] Synthetic users exist

[ ] Behavioral profiles are generated

[ ] Normal session works

[ ] Suspicious session works

[ ] Compromised session works

[ ] Authentication remains valid in compromised scenario

[ ] Behavioral contradiction is detected

[ ] Risk score is calculated

[ ] Attack hypotheses are generated

[ ] Counterfactual explanation works

[ ] Recommendation is generated

[ ] Live event stream works

[ ] Dashboard charts work

[ ] Model metrics come from actual evaluation

[ ] Tests pass

[ ] README is complete

[ ] No real credentials are used

[ ] No real attacks are performed

---

# 35. MOST IMPORTANT PRINCIPLE

The final project should tell one clear story:

**Authentication can prove that credentials are valid.**

**CCIS determines whether the behavior is consistent with the legitimate user's behavioral identity.**

Therefore:

```text
VALID CREDENTIALS
        ≠
VALID BEHAVIOR
```

This distinction is the central idea of the entire project.

Build every major feature around this principle.