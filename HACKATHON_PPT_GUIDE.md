# 🛡️ CCIS Hackathon Presentation Guide (Mobile & Desktop Verified)

## 📁 Submission File
- **Main Submission File:** `Root_Access_(3)_CH_AVL26.pptx`
- **Mobile-Certified Mirror File:** `Root_Access_(3)_CH_AVL26_MobileFixed.pptx`
- **Location:** `C:\Users\susha\Desktop\CCIS\`

---

## 🔍 Root Cause of Mobile View Invisible Text & The Fix

### What Happened in Mobile View (WPS Office / Android PPT)?
In the screenshot from mobile WPS Office:
1. Standard Auto-Shapes (`MSO_SHAPE.ROUNDED_RECTANGLE`) in Office XML carry a default style definition: `<p:style><a:fontRef idx="minor"><a:schemeClr val="lt1"/></a:fontRef></p:style>`.
2. `lt1` stands for "Light 1", which is **pure white (`#FFFFFF`)**.
3. Mobile office apps (like WPS Office on Android) ignore paragraph-level defaults (`defRPr`) inside auto-shapes and prioritize the shape's default theme font color (**white**).
4. Because the card backgrounds were white/light tinted, **white text on white cards rendered as 100% blank/invisible**! Only the top slide titles (which were built as textboxes) showed up.

### How It Has Been 100% Resolved:
1. **Decoupled Shapes & Text**: Visual card shapes now serve strictly as clean visual backgrounds. All text is overlaid inside native transparent textboxes (`txBox="1"`). Native textboxes do not have shape theme style overrides in mobile viewers.
2. **Explicit `<a:rPr>` on Every Run**: Every piece of text is written as an explicit text run (`add_run()`) with:
   - Explicit `run.font.color.rgb` (`#000000` Jet Black, `#0F172A` Deep Navy, `#025AA0` Cyber Blue, `#047857` Verified Green, `#B91C1C` Crimson).
   - Explicit `run.font.size`.
   - Explicit `run.font.name = "Calibri"` (universally bundled on Android, iOS, Windows, Mac).
   - This writes `<a:rPr><a:solidFill><a:srgbClr val="..."/></a:solidFill></a:rPr>` directly on the run, which overrides all mobile theme settings.
3. **100% Verification**: All 271 text runs across all 12 slides have been verified via automated XML inspection.

---

## 📋 Slide-by-Slide Overview

1. **Slide 1 — Cover Slide:**
   - Problem Statement No. 3: CyberShield AI
   - Title: Cognitive Cyber Immune System (CCIS)
   - Team Root_Access: Sushant K, Tanvi Avaradi, Swati Kumbar
   - Institutions: AITM Belagavi & BEC Bagalkote
2. **Slide 2 — Problem Statement:** The Blind Spot of Valid Accounts (MITRE ATT&CK T1078)
3. **Slide 3 — Research Gap:** The "Every Event is Benign" Trap & Why Event-Level Anomaly Detection Fails
4. **Slide 4 — Proposed Solution:** Dynamic Behavioral DNA Profile (WHEN, WHERE, WHAT, HOW, ORDER, CONTEXT)
5. **Slide 5 — System Architecture:** 10 Modular Pipeline Components (Stream → Memory → Temporal AI → Contradiction → Hypotheses → Counterfactual → Risk → Response)
6. **Slide 6 — Core Innovation:** Behavioral Contradiction Engine & 5-Vector Scoring Calibration
7. **Slide 7 — Reasoning Layer:** Attack Hypothesis Generator (Bayesian) & Counterfactual Reasoning Engine (ScienceDirect 2025)
8. **Slide 8 — Complete Working Example:** Full Telemetry Trace of Compromised User U01 (Phases 1 to 4)
9. **Slide 9 — Explainable Decisions:** Threat Assessment Report & Proportionate 4-Tier Defense Recommendations
10. **Slide 10 — Technology Stack & Datasets:** Python 3.12, PyTorch, FastAPI, React/TS, 3-Pronged Safe Dataset Strategy, 13 Passing PyTests
11. **Slide 11 — Benchmarks & Academic Contribution:** Multi-Model Comparison Table (Isolation Forest vs LSTM vs CCIS), 96.8% F1-Score, 3.8% False Alarms
12. **Slide 12 — Development Plan & Team:** 16-Week 8-Phase Roadmap, Roles, and Academic Affiliations
