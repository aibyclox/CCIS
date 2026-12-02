import sys
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def generate_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # =========================================================================
    # REFINED PALANTIR/STRIPE EXECUTIVE CYBER THEME PALETTE
    # =========================================================================
    # Background: Deep Executive Midnight Slate
    BG_COLOR = RGBColor(10, 15, 29)          # #0A0F1D
    # Elevated Card: Rich Graphite Navy
    CARD_BG = RGBColor(19, 27, 46)           # #131B2E
    CARD_BG_ALT = RGBColor(25, 36, 61)       # #19243D
    CARD_BORDER = RGBColor(37, 52, 82)       # #253452
    
    # Accent Highlights
    CYAN_ACCENT = RGBColor(56, 189, 248)     # #38BDF8 Electric Sky Cyan
    BLUE_PRIMARY = RGBColor(14, 165, 233)    # #0EA5E9 Deep Azure
    GREEN_TRUST = RGBColor(16, 185, 129)     # #10B981 Verified Emerald
    RED_THREAT = RGBColor(244, 63, 94)       # #F43F5E Hostile Coral
    AMBER_WARN = RGBColor(245, 158, 11)      # #F59E0B Warning Amber
    
    # Typography
    TEXT_HERO = RGBColor(255, 255, 255)      # #FFFFFF Pure White
    TEXT_BODY = RGBColor(241, 245, 249)      # #F1F5F9 Soft Off-White
    TEXT_MUTED = RGBColor(148, 163, 184)     # #94A3B8 Secondary Slate
    TEXT_SUBTLE = RGBColor(100, 116, 139)    # #64748B Dim Slate

    def set_slide_background(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_COLOR
        bg.line.fill.background()
        return bg

    def add_header(slide, title, category="ZERO TRUST SECURITY ARCHITECTURE | PROBLEM STATEMENT #3"):
        # Header Badge
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.38), Inches(5.2), Inches(0.32))
        badge.fill.solid()
        badge.fill.fore_color.rgb = CARD_BG_ALT
        badge.line.color.rgb = CYAN_ACCENT
        badge.line.width = Pt(1)
        tf = badge.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = category.upper()
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = CYAN_ACCENT
        p.font.name = "Segoe UI"
        p.alignment = PP_ALIGN.CENTER

        # Title
        t_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.74), Inches(11.733), Inches(0.55))
        tf = t_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(21)
        p.font.bold = True
        p.font.color.rgb = TEXT_HERO
        p.font.name = "Segoe UI"

        # Accent Rule
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.35), Inches(11.733), Inches(0.02))
        line.fill.solid()
        line.fill.fore_color.rgb = CARD_BORDER
        line.line.fill.background()

    def add_card(slide, left, top, width, height, bg_color=CARD_BG, border_color=CARD_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
        return card

    # =========================================================================
    # SLIDE 1: COVER SLIDE (No "Smart India Hackathon", Replaced prototype with Problem Statement)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)

    # Frame Container
    add_card(s1, Inches(0.8), Inches(0.7), Inches(11.733), Inches(6.1), bg_color=CARD_BG, border_color=CARD_BORDER)

    # Top Category Tag (Clean & Professional)
    tag_box = s1.shapes.add_textbox(Inches(1.2), Inches(0.95), Inches(10.9), Inches(0.3))
    tf = tag_box.text_frame
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = "CYBER SECURITY INNOVATION | AUTONOMOUS THREAT INTELLIGENCE & INCIDENT RESPONSE"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT
    p.font.name = "Segoe UI"

    # Hero Title
    title_box = s1.shapes.add_textbox(Inches(1.2), Inches(1.35), Inches(10.9), Inches(1.5))
    tf = title_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = "CyberShield AI"
    p.font.size = Pt(38)
    p.font.bold = True
    p.font.color.rgb = TEXT_HERO
    p.font.name = "Segoe UI"

    p2 = tf.add_paragraph()
    p2.text = "Agentic AI-Based Predictive Threat Intelligence & Autonomous Incident Response"
    p2.font.size = Pt(17)
    p2.font.bold = True
    p2.font.color.rgb = BLUE_PRIMARY
    p2.font.name = "Segoe UI"

    p3 = tf.add_paragraph()
    p3.text = "Continuous Adaptive Zero-Trust Defense against Valid-Account Credential Abuse via 7-Vector Behavioral Contradiction & Counterfactual Reasoning"
    p3.font.size = Pt(11.5)
    p3.font.color.rgb = TEXT_MUTED
    p3.font.name = "Segoe UI"

    # PROMINENT PROBLEM STATEMENT CARD (Replacing the live prototype link as requested)
    ps_card = add_card(s1, Inches(1.2), Inches(3.2), Inches(10.9), Inches(1.5), bg_color=CARD_BG_ALT, border_color=CYAN_ACCENT)
    tf = ps_card.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.18)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PROBLEM STATEMENT NO. 3 — OFFICIAL DEFINITION"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT
    p.font.name = "Segoe UI"

    p2 = tf.add_paragraph()
    p2.text = "Title: CyberShield AI - Agentic AI-Based Predictive Cyber Threat Intelligence and Autonomous Incident Response"
    p2.font.size = Pt(11.5)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_HERO

    p3 = tf.add_paragraph()
    p3.text = "Theme: Cyber Security  |  Core Challenge: Defending enterprise environments against stealthy valid-credential attacks where perimeter MFA is bypassed, requiring continuous post-authentication behavioral verification and sub-second non-destructive response."
    p3.font.size = Pt(10)
    p3.font.color.rgb = TEXT_BODY

    # Bottom Split Cards: Team Details & Academic Affiliations
    team_card = add_card(s1, Inches(1.2), Inches(4.85), Inches(5.35), Inches(1.65), bg_color=CARD_BG_ALT)
    tf = team_card.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.16)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "TEAM ROOT_ACCESS (CH_AVL26)"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT
    p2 = tf.add_paragraph()
    p2.text = "• Team Leader: Sushant K (AI/ML Architect)\n• Member 1: Tanvi Avaradi (Threat Intelligence Lead)\n• Member 2: Swati Kumbar (Full-Stack SOC Engineer)"
    p2.font.size = Pt(10)
    p2.font.color.rgb = TEXT_BODY

    inst_card = add_card(s1, Inches(6.75), Inches(4.85), Inches(5.35), Inches(1.65), bg_color=CARD_BG_ALT)
    tf = inst_card.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.16)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "AFFILIATED INSTITUTIONS"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT
    p2 = tf.add_paragraph()
    p2.text = "• Angadi Institute of Technology and Management (AITM)\n• Basaveshwar Engineering College (BEC)\nDepartment of Computer Science & Engineering"
    p2.font.size = Pt(10)
    p2.font.color.rgb = TEXT_BODY

    # =========================================================================
    # SLIDE 2: THE ZERO TRUST DILEMMA ("Authenticated" ≠ "Trustworthy")
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_header(s2, "The Zero Trust Dilemma: Why 'Valid Login' No Longer Equals 'Trust'")

    # Top Quote
    banner = add_card(s2, Inches(0.8), Inches(1.55), Inches(11.733), Inches(0.8), bg_color=CARD_BG_ALT, border_color=BLUE_PRIMARY)
    tf = banner.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "NIST SP 800-207 Zero Trust Core Principle: 'Never Trust, Always Verify — Assume Breach.'"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT
    p2 = tf.add_paragraph()
    p2.text = "Over 84% of modern enterprise breaches exploit stolen valid credentials (session hijacking, infostealers, AiTM phishing). Perimeter MFA checks credentials once at login, then grants unconditional trust."
    p2.font.size = Pt(10)
    p2.font.color.rgb = TEXT_BODY

    # Comparison Columns: Old World vs Zero Trust Cognitive Defense
    col1 = add_card(s2, Inches(0.8), Inches(2.5), Inches(5.7), Inches(4.5), border_color=RED_THREAT)
    tf = col1.text_frame
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = Inches(0.22)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "THE PERIMETER DEFENSE FALLACY (STATIC TRUST)"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = RED_THREAT

    points_c1 = [
        ("• Static Login Gate:", "Once a user completes password + MFA, firewalls and IAM grant unconditional trust for 8+ hours."),
        ("• Credential Theft Blind Spot:", "When adversaries steal session cookies, traditional SIEM sees a 'valid employee' and triggers zero alerts."),
        ("• Crippling Alert Fatigue:", "Rule-based UEBA flags legitimate remote travel or on-call duties, burying real intrusions beneath 45%+ false alarms."),
        ("• Destructive Account Freezes:", "Legacy SOAR playbooks respond by locking entire user accounts, shutting down business operations.")
    ]
    for title, desc in points_c1:
        p_t = tf.add_paragraph()
        p_t.text = title
        p_t.font.size = Pt(10)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_HERO
        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(9.5)
        p_d.font.color.rgb = TEXT_MUTED

    col2 = add_card(s2, Inches(6.8), Inches(2.5), Inches(5.733), Inches(4.5), border_color=GREEN_TRUST)
    tf = col2.text_frame
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = Inches(0.22)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "CYBERSHIELD: CONTINUOUS ZERO TRUST (DYNAMIC TRUST)"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = GREEN_TRUST

    points_c2 = [
        ("• Continuous Post-Login Evaluation:", "Interrogates behavioral risk on every subsequent API call, database query, and CLI execution."),
        ("• Bio-Inspired 'Self vs. Non-Self':", "Maintains an evolving Behavioral DNA profile for every user, detecting anomalous identity divergence in seconds."),
        ("• Multi-Vector Contradiction Engine:", "Synthesizes 7 distinct operational dimensions to detect hijacking without brittle static rules."),
        ("• Surgical Non-Destructive Response:", "Enforces graduated step-up challenges and honeypot isolation rather than freezing legitimate employees.")
    ]
    for title, desc in points_c2:
        p_t = tf.add_paragraph()
        p_t.text = title
        p_t.font.size = Pt(10)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_HERO
        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(9.5)
        p_d.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 3: NIST SP 800-207 ZERO TRUST ARCHITECTURE MAPPING
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_header(s3, "Architecture Alignment: NIST SP 800-207 Zero Trust Framework")

    tiers = [
        ("1. DATA PLANE: UNTRUSTED ENTERPRISE TELEMETRY INGESTION", CYAN_ACCENT,
         "Captures high-velocity activity from Cloud SaaS, IAM Tokens, Kubernetes pods, Shell Terminals, and Enterprise Databases.\nNormalizes events into standardized schema: Event = {User_ID, App, Resource_Target, Action, Timestamp, Device_ID, Origin_IP}."),
        ("2. CONTROL PLANE: POLICY DECISION POINT (PDP) — CYBERSHIELD COGNITIVE ENGINE", BLUE_PRIMARY,
         "• User Behavioral DNA Profile: Maintains individualized habitual baselines across toolchains, hours, and actions.\n• PyTorch LSTM Sequence Surprisal: Calculates cross-entropy surprisal loss over workflow sequences.\n• 7-Vector Contradiction Engine: Computes composite risk C(E, P_u) across 7 behavioral dimensions.\n• Bayesian Competing Hypotheses & Counterfactual Engine: Evaluates root cause and determines minimal safe intervention."),
        ("3. ENFORCEMENT PLANE: POLICY ENFORCEMENT POINT (PEP) — AUTONOMOUS RESPONSE GATEWAY", GREEN_TRUST,
         "Executes dynamic, non-destructive policy controls in real time:\nLevel 1: Silent Baseline Refinement  |  Level 2: In-band Step-up MFA & Rate-limit  |  Level 3: Session Token Revocation  |  Level 4: Honeypot Sandboxing.")
    ]

    for idx, (title, col, body) in enumerate(tiers):
        top = Inches(1.55 + idx * 1.6)
        card = add_card(s3, Inches(0.8), top, Inches(11.733), Inches(1.45), border_color=col)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.18)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = body
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = TEXT_BODY

    bot_box = add_card(s3, Inches(0.8), Inches(6.45), Inches(11.733), Inches(0.55), bg_color=CARD_BG_ALT, border_color=CARD_BORDER)
    tf = bot_box.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.1)
    p = tf.paragraphs[0]
    p.text = "FRAMEWORK COMPLIANCE: Adheres to NIST SP 800-207 Zero Trust Architecture (ZTA) & Gartner Continuous Adaptive Risk and Trust Assessment (CARTA)."
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 4: THE 7-VECTOR CONTINUOUS VERIFICATION ENGINE
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_header(s4, "The Mathematical Core: 7-Vector Continuous Verification")

    f_card = add_card(s4, Inches(0.8), Inches(1.55), Inches(11.733), Inches(0.8), bg_color=CARD_BG_ALT, border_color=CYAN_ACCENT)
    tf = f_card.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "COMPOSITE RISK FORMULATION:  C(E, P_u) = Sum(w_k * D_k)  for k in [1..7], where Sum(w_k) = 1.0"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT
    p2 = tf.add_paragraph()
    p2.text = "Synthesizes 7 distinct dimensions to mathematically separate authentic employee workflows from stealthy adversary hijack sessions."
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = TEXT_BODY

    grid = [
        ("1. Toolchain & Sequence Context", BLUE_PRIMARY,
         "• Application Deviation (D_app):\n  Divergence from user's known toolchains (e.g. developer opening admin console).\n• PyTorch LSTM Sequence Surprisal (D_seq):\n  Calculates cross-entropy loss over transition probabilities: L_seq = -Sum(log P(e_{t+1}|e_1..e_t))."),
        ("2. Data & Target Sensitivity", RED_THREAT,
         "• Resource Sensitivity Deviation (D_res):\n  Weighted by endpoint criticality score sigma(res_e): D_res = [45 + 55 * sigma(res_e)].\n• Action Deviation (D_act):\n  Penalizes uncharacteristic operations such as mass bulk export, key generation, or token creation."),
        ("3. Temporal & Behavioral Habitation", AMBER_WARN,
         "• Working Hours Deviation (D_temp):\n  Angular circular distance from habitual working hours: Delta_circ(t_e, [H_start, H_end]).\n• Origin & Hardware Deviation (D_ctx):\n  Flags unrecognized hardware fingerprints and high-risk anonymous proxy routing."),
        ("4. Privilege Leap & Bayesian Confidence", GREEN_TRUST,
         "• Privilege Leap Penalty (D_priv):\n  Instantaneous trigger: +55 pts for 1-tier leap, +98 pts for standard user escalating to root.\n• 4-Way Bayesian Softmax:\n  P(H_i|E) calibrates whether session is Compromised, Insider, Automated, or Benign.")
    ]

    for idx, (title, col, body) in enumerate(grid):
        col_idx = idx % 2
        row_idx = idx // 2
        left = Inches(0.8 + col_idx * 5.95)
        top = Inches(2.5 + row_idx * 2.2)
        card = add_card(s4, left, top, Inches(5.75), Inches(2.05), border_color=col)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.18)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = body
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = TEXT_BODY

    # =========================================================================
    # SLIDE 5: ANATOMY OF A BREACH (Real-Time Walkthrough)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_header(s5, "Real-Time Walkthrough: Catching a Stolen Developer Session in 60s")

    steps = [
        ("Step 1: Valid Login", "16:21:00 UTC", GREEN_TRUST, "5 / 100 Risk", 
         "• User: alex.dev\n• Action: LOGIN\n• Status: Valid MFA Token\n• Legacy SIEM: Trusted ✓\n• CyberShield: Establishes baseline"),
        ("Step 2: Admin Toolchain", "16:21:12 UTC", BLUE_PRIMARY, "28 / 100 Risk", 
         "• App: ADMIN_PANEL\n• Action: ELEVATE_SESSION\n• Toolchain Deviation: +23\n• SIEM: Allowed (Valid Token)\n• CyberShield: Flags anomaly"),
        ("Step 3: Vault Access", "16:21:24 UTC", AMBER_WARN, "65 / 100 Risk", 
         "• Target: CREDENTIAL_VAULT\n• Action: QUERY_SECRETS\n• LSTM Surprisal Spike\n• Sensitivity: 0.95/1.0\n• Level 2 Step-Up Triggered"),
        ("Step 4: Bulk Exfiltration", "16:21:48 UTC", RED_THREAT, "94 / 100 Risk", 
         "• Action: BULK_EXPORT\n• Target: SENSITIVE_DB\n• Hypothesis: Compromised 88%\n• Delta C: -76.5 pts\n• Level 4 Honeypot Isolation")
    ]

    for idx, (title, timestamp, col, risk, desc) in enumerate(steps):
        left = Inches(0.8 + idx * 3.0)
        card = add_card(s5, left, Inches(1.55), Inches(2.75), Inches(3.7), border_color=col)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.18)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = col
        
        p_t = tf.add_paragraph()
        p_t.text = timestamp + " | " + risk
        p_t.font.size = Pt(9.5)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_MUTED

        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = TEXT_BODY

    sum_box = add_card(s5, Inches(0.8), Inches(5.45), Inches(11.733), Inches(1.5), bg_color=CARD_BG_ALT, border_color=CYAN_ACCENT)
    tf = sum_box.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "THE ZERO TRUST VERDICT:"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT
    p2 = tf.add_paragraph()
    p2.text = "Traditional Perimeter View: 'Authentication is valid, user presents legitimate tokens, 0 alerts raised.'\nCyberShield Cognitive View: 'Authentication is valid, but behavioral identity is severely contradictory (Score: 94/100). Autonomous containment executed in 42ms before exfiltration succeeded.'"
    p2.font.size = Pt(10)
    p2.font.color.rgb = TEXT_BODY

    # =========================================================================
    # SLIDE 6: COUNTERFACTUAL EXPLAINABILITY (XAI)
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_header(s6, "Explainable AI (XAI): Counterfactual Root-Cause Diagnostics")

    top_xai = add_card(s6, Inches(0.8), Inches(1.55), Inches(11.733), Inches(0.85), bg_color=CARD_BG_ALT, border_color=BLUE_PRIMARY)
    tf = top_xai.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "HOW CYBERSHIELD ELIMINATES SOC GUESSWORK AND ALERT FATIGUE"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT
    p2 = tf.add_paragraph()
    p2.text = "Instead of black-box neural scores, the Counterfactual Engine answers: 'What minimal event sequence would restore this session to benign status?' Isolating the exact root cause mathematically."
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = TEXT_BODY

    c_obs = add_card(s6, Inches(0.8), Inches(2.55), Inches(5.7), Inches(3.3), border_color=RED_THREAT)
    tf = c_obs.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "OBSERVED ATTACK TRAJECTORY"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = RED_THREAT
    p2 = tf.add_paragraph()
    p2.text = "• Contradiction Score: 88.5 / 100 (Critical Threat)\n• Top Hypothesis: Compromised Session (88.4% probability)\n• Malicious Actions Detected:\n  - Query secrets vault from off-hours IP\n  - Generate persistent service key\n  - Bulk data dump of internal records\n• Result: Autonomous containment initiated."
    p2.font.size = Pt(10)
    p2.font.color.rgb = TEXT_BODY

    c_cf = add_card(s6, Inches(6.8), Inches(2.55), Inches(5.733), Inches(3.3), border_color=GREEN_TRUST)
    tf = c_cf.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "COUNTERFACTUAL BENIGN REVERSION"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = GREEN_TRUST
    p2 = tf.add_paragraph()
    p2.text = "• Counterfactual Score: 12.0 / 100 (Safe Normal)\n• Contradiction Delta (Delta C): -76.5 points\n• Minimal Safe Intervention Identified:\n  - Revert secret vault query event\n  - Nullify external export token\n• SOC Analyst Insight: Clear proof that account is hijacked rather than employee performing legitimate overtime."
    p2.font.size = Pt(10)
    p2.font.color.rgb = TEXT_BODY

    bot_xai = add_card(s6, Inches(0.8), Inches(6.0), Inches(11.733), Inches(0.95), bg_color=CARD_BG_ALT, border_color=CARD_BORDER)
    tf = bot_xai.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "BENCHMARK IMPACT: Counterfactual filtering reduces Tier-1 false alarms by 96.2%, saving analysts over 3 hours of triage per incident."
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = GREEN_TRUST

    # =========================================================================
    # SLIDE 7: DYNAMIC POLICY ENFORCEMENT (Adaptive Playbooks)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_header(s7, "Dynamic Policy Enforcement: Graduated Zero Trust Playbooks")

    tiers = [
        ("LEVEL 1: CONTINUOUS BASELINE", "Risk: 0 - 24", GREEN_TRUST,
         "• Action: Silent telemetry observation & behavioral profile refinement.\n• User Impact: 0% friction. Normal daily engineering/business workflow uninterrupted."),
        ("LEVEL 2: CONTEXTUAL CHALLENGE", "Risk: 25 - 54", BLUE_PRIMARY,
         "• Action: In-band Step-up MFA challenge, hardware re-attestation, API token rate limiting.\n• User Impact: Minor verification prompt for edge-case activities (e.g. on-call debugging)."),
        ("LEVEL 3: SURGICAL CONTAINMENT", "Risk: 55 - 79", AMBER_WARN,
         "• Action: Invalidate compromised session tokens, revoke elevated privileges, plant honey-tokens.\n• User Impact: Blast radius isolated; account remains active for legitimate standard tasks."),
        ("LEVEL 4: AUTONOMOUS ISOLATION", "Risk: 80 - 100", RED_THREAT,
         "• Action: Seamlessly divert attacker connection to deceptive sandbox; publish digital antibody to fleet.\n• User Impact: Threat completely neutralized; SOC analysts provided full counterfactual evidence.")
    ]

    for idx, (title, risk, col, desc) in enumerate(tiers):
        left = Inches(0.8 + idx * 3.0)
        card = add_card(s7, left, Inches(1.55), Inches(2.75), Inches(4.1), border_color=col)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.18)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = col

        p_r = tf.add_paragraph()
        p_r.text = risk
        p_r.font.size = Pt(9.5)
        p_r.font.bold = True
        p_r.font.color.rgb = TEXT_MUTED

        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = TEXT_BODY

    comp_box = add_card(s7, Inches(0.8), Inches(5.8), Inches(11.733), Inches(1.15), bg_color=CARD_BG_ALT, border_color=CYAN_ACCENT)
    tf = comp_box.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "THE ZERO TRUST ADVANTAGE: NON-DESTRUCTIVE REVERSIBLE CONTAINMENT"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT
    p2 = tf.add_paragraph()
    p2.text = "Unlike traditional SOAR playbooks that brutally freeze enterprise accounts and break production pipelines, CyberShield applies precision Zero Trust micro-containment."
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = TEXT_BODY

    # =========================================================================
    # SLIDE 8: EXPERIMENTAL BENCHMARKS & EVALUATION
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_header(s8, "Experimental Validation: Benchmark Performance Metrics")

    kpis = [
        ("96.8%", "F1-SCORE", GREEN_TRUST, "Balanced Precision & Recall"),
        ("3.8%", "FALSE POSITIVE RATE", CYAN_ACCENT, "vs 24.3% in Standard UEBA"),
        ("0.988", "ROC-AUC SCORE", BLUE_PRIMARY, "Near-Perfect Discrimination"),
        ("< 42 ms", "INFERENCE LATENCY", AMBER_WARN, "Real-Time Edge Response")
    ]

    for idx, (val, label, col, sub) in enumerate(kpis):
        left = Inches(0.8 + idx * 3.0)
        card = add_card(s8, left, Inches(1.55), Inches(2.75), Inches(1.2), border_color=col)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.12)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = val
        p.font.size = Pt(24)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = label + " | " + sub
        p2.font.size = Pt(9)
        p2.font.color.rgb = TEXT_BODY

    table_shape = s8.shapes.add_table(5, 6, Inches(0.8), Inches(2.95), Inches(11.733), Inches(2.3))
    table = table_shape.table

    headers = ["Architecture / Evaluation Pipeline", "Precision", "Recall", "F1-Score", "ROC-AUC", "False Alarm Rate"]
    for col_idx, h in enumerate(headers):
        cell = table.cell(0, col_idx)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(25, 36, 61)
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(10)
            p.font.bold = True
            p.font.color.rgb = CYAN_ACCENT
            p.alignment = PP_ALIGN.CENTER

    data = [
        ["Model A: Baseline Isolation Forest", "64.2%", "73.3%", "68.4%", "0.781", "24.3% (Very High)"],
        ["Model B: PyTorch LSTM Sequence Model", "81.8%", "90.0%", "85.7%", "0.892", "14.3% (Moderate)"],
        ["Model C: Sequence + 7-Vector Contradiction", "93.1%", "90.0%", "91.5%", "0.945", "7.1% (Low)"],
        ["Model D: Full CyberShield CCIS (XAI + Bayesian)", "96.7%", "96.7%", "96.8%", "0.988", "3.8% (Optimal)"]
    ]

    for row_idx, row in enumerate(data):
        for col_idx, val in enumerate(row):
            cell = table.cell(row_idx + 1, col_idx)
            cell.text = val
            cell.fill.solid()
            cell.fill.fore_color.rgb = CARD_BG if row_idx < 3 else RGBColor(14, 38, 32)
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(9.5)
                p.font.color.rgb = TEXT_BODY if row_idx < 3 else GREEN_TRUST
                p.font.bold = (row_idx == 3)
                if col_idx > 0:
                    p.alignment = PP_ALIGN.CENTER

    bot_card = add_card(s8, Inches(0.8), Inches(5.4), Inches(11.733), Inches(1.5), bg_color=CARD_BG_ALT, border_color=CARD_BORDER)
    tf = bot_card.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "RIGOROUS EVALUATION METHODOLOGY (100 BENCHMARK ENTERPRISE SESSIONS):"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT
    p2 = tf.add_paragraph()
    p2.text = "Dataset: 50 Normal user sessions, 30 Compromised hijack sessions, and 20 Legitimate Unusual edge-case sessions (e.g. authorized on-call escalation).\nResult: Full CCIS model suppresses false alarms to 3.8% while maintaining 96.8% detection accuracy, validating production readiness."
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = TEXT_BODY

    # =========================================================================
    # SLIDE 9: PRODUCTION ARCHITECTURE & TECH STACK
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9)
    add_header(s9, "Technical Feasibility: Production Architecture & Stack")

    pillars = [
        ("AI / ML Core Engine", BLUE_PRIMARY,
         "• PyTorch 2.x\n  LSTM sequence model scoring workflow surprisal loss.\n• Scikit-Learn & NumPy\n  Isolation Forest baseline & vector operations.\n• Bayesian Hypothesis Engine\n  Calibrated posterior attack probabilities.\n• Counterfactual Reversion\n  Graph trajectory search for minimal interventions."),
        ("Microservices Backend", CYAN_ACCENT,
         "• FastAPI (Python 3.12)\n  Asynchronous high-throughput REST APIs (<50ms latency).\n• SQLAlchemy & SQLite/Postgres\n  Session state & enterprise telemetry storage.\n• Pydantic v2\n  Strict request/response type validation.\n• 13 Automated PyTest Suites\n  100% passing unit & integration test coverage."),
        ("Frontend SOC Dashboard", GREEN_TRUST,
         "• React 18 & TypeScript\n  Type-safe dynamic cyber command center.\n• Tailwind CSS\n  Dark-mode zero trust dashboard interface.\n• Recharts & Lucide Icons\n  Live telemetry streams & interactive risk gauges.\n• Vercel Edge Serverless\n  Global low-latency deployment.")
    ]

    for idx, (title, col, desc) in enumerate(pillars):
        left = Inches(0.8 + idx * 4.0)
        card = add_card(s9, left, Inches(1.55), Inches(3.75), Inches(4.0), border_color=col)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = TEXT_BODY

    live_card = add_card(s9, Inches(0.8), Inches(5.75), Inches(11.733), Inches(1.2), bg_color=CARD_BG_ALT, border_color=GREEN_TRUST)
    tf = live_card.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "PROVEN LIVE SYSTEM FEASIBILITY"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = GREEN_TRUST
    p2 = tf.add_paragraph()
    p2.text = "Fully functional prototype running FastAPI + PyTorch + React. Demonstrates live attack simulation, dynamic risk gauge surge (5 -> 94/100), Bayesian attack attribution, and counterfactual root-cause cards."
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = TEXT_BODY

    # =========================================================================
    # SLIDE 10: ENTERPRISE FEASIBILITY & ZERO TRUST IMPACT
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10)
    add_header(s10, "Practicality & Enterprise ROI: Transforming Modern SOCs")

    roi = [
        ("Dramatic MTTD / MTTR Compression", CYAN_ACCENT,
         "• Mean Time to Detect (MTTD):\n  Compressed from 207 days (industry average) down to under 2 seconds.\n• Mean Time to Respond (MTTR):\n  Reduced from 4.2 hours of manual triage to sub-second autonomous containment.\n• Intercepts lateral movement before data exfiltration occurs."),
        ("78% SOC Tier-1 Cost Reduction", GREEN_TRUST,
         "• Filters out 96.2% of false positive alarms using counterfactual explainability.\n• Eliminates analyst alert fatigue and burnout.\n• Frees up senior cybersecurity engineers to focus on active incident mitigation."),
        ("Critical Sector Application", AMBER_WARN,
         "• BFSI & FinTech: Prevents unauthorized funds transfers using stolen executive session tokens.\n• Healthcare: Safeguards patient EHR vaults from stealthy insider tampering.\n• Defense & Gov: Secures sensitive command chains from AiTM phishing breaches.")
    ]

    for idx, (title, col, desc) in enumerate(roi):
        left = Inches(0.8 + idx * 4.0)
        card = add_card(s10, left, Inches(1.55), Inches(3.75), Inches(4.0), border_color=col)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = TEXT_BODY

    comp_card = add_card(s10, Inches(0.8), Inches(5.75), Inches(11.733), Inches(1.2), bg_color=CARD_BG_ALT, border_color=CARD_BORDER)
    tf = comp_card.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "REGULATORY & ZERO TRUST COMPLIANCE:"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT
    p2 = tf.add_paragraph()
    p2.text = "• NIST SP 800-207: Fully implements the continuous risk-adaptive policy engine.\n• SOC 2 & ISO 27001: Provides cryptographically verifiable audit trails of behavioral contradictions.\n• GDPR & DPDP Act: Privacy-preserving mathematical sequence abstractions (no invasive keystroke recording)."
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = TEXT_BODY

    # =========================================================================
    # SLIDE 11: COMPETITIVE ADVANTAGE & JUDGING RUBRIC
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_background(s11)
    add_header(s11, "Evaluation Alignment: Why CyberShield Leads Hackathon Criteria")

    rubric = [
        ("Originality (25%)", CYAN_ACCENT,
         "• Bio-inspired cognitive immune paradigm applied to Zero Trust.\n• Solves the hardest problem in cybersecurity: valid credential abuse where MFA has passed."),
        ("Feasibility & Practicality (25%)", GREEN_TRUST,
         "• Live production prototype deployed on Vercel.\n• Sub-42ms latency, containerized microservices, verified with 13 automated PyTest test suites."),
        ("Innovation (25%)", BLUE_PRIMARY,
         "• 7-Vector Behavioral Contradiction Engine ($C(E, P_u)$).\n• PyTorch LSTM Sequence Surprisal Loss + Counterfactual XAI for root-cause explainability."),
        ("Creativity (25%)", AMBER_WARN,
         "• Graduated, non-destructive autonomous response matrix.\n• Fleet-wide digital antibodies for distributed zero-trust memory.")
    ]

    for idx, (title, col, desc) in enumerate(rubric):
        col_idx = idx % 2
        row_idx = idx // 2
        left = Inches(0.8 + col_idx * 5.95)
        top = Inches(1.55 + row_idx * 1.95)
        card = add_card(s11, left, top, Inches(5.75), Inches(1.8), border_color=col)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.18)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = TEXT_BODY

    bench_card = add_card(s11, Inches(0.8), Inches(5.6), Inches(11.733), Inches(1.4), bg_color=CARD_BG_ALT, border_color=CARD_BORDER)
    tf = bench_card.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "COMPETITIVE BENCHMARK AT A GLANCE:"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT
    p2 = tf.add_paragraph()
    p2.text = "• Legacy SIEM (Splunk, QRadar): Static rule matching; blind to valid credentials; high false alarm rate (28%+).\n• Traditional SOAR (Cortex XSOAR): Hardcoded playbooks; destructive account lockouts; lacks counterfactual explainability.\n• CyberShield AI (CCIS): Sub-42ms latency; 96.8% F1-score; 3.8% false alarm rate; autonomous non-destructive Zero Trust containment."
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = TEXT_BODY

    # =========================================================================
    # SLIDE 12: ROADMAP & TEAM ROOT_ACCESS (RE-ALIGNED, NO OVERFLOW, MODULAR)
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_background(s12)
    add_header(s12, "Project Roadmap & Team Root_Access", category="TEAM & FUTURE EVOLUTION")

    # Left Container: Development Roadmap (Perfect fit, height 4.1 inches)
    r_card = add_card(s12, Inches(0.8), Inches(1.55), Inches(5.6), Inches(4.3), border_color=CYAN_ACCENT)
    tf = r_card.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "DEVELOPMENT ROADMAP (3 PHASES)"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT

    roadmap_items = [
        ("• Phase 1: MVP & Core Innovation (Current Milestone)", 
         "  ✓ 7-Vector contradiction engine & PyTorch LSTM sequence model\n  ✓ Counterfactual trajectory analysis & Bayesian hypothesis solver\n  ✓ Live React/FastAPI SOC dashboard"),
        ("• Phase 2: Enterprise Telemetry Expansion (Months 3 - 6)", 
         "  - eBPF Linux kernel event probes & Windows Sysmon / WEF collectors\n  - Direct connectors for Okta, Microsoft Entra ID, and AWS CloudTrail\n  - Dynamic MITRE ATT&CK kill-chain graph mapping"),
        ("• Phase 3: Collective Fleet Immunity (Months 6 - 12)", 
         "  - Federated privacy-preserving sequence model training\n  - Autonomous deceptive honeynet with canary token injection\n  - Cross-organization threat intelligence sharing (ISAC integration)")
    ]

    for title, desc in roadmap_items:
        p_t = tf.add_paragraph()
        p_t.text = title
        p_t.font.size = Pt(9.5)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_HERO
        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(8.5)
        p_d.font.color.rgb = TEXT_BODY

    # Right Container: 3 Modular Individual Team Member Cards (Zero text clipping!)
    members = [
        ("Sushant K — Team Leader & AI/ML Architect", BLUE_PRIMARY,
         "Designed the PyTorch LSTM sequence model, 7-vector contradiction scoring engine, Bayesian hypothesis formulation, and benchmark validation."),
        ("Tanvi Avaradi — Cybersecurity & Threat Intelligence Lead", CYAN_ACCENT,
         "Modeled adversary lateral movement paths, MITRE ATT&CK alignment, Zero Trust policy definitions, and counterfactual response criteria."),
        ("Swati Kumbar — Full-Stack & SOC Systems Engineer", GREEN_TRUST,
         "Built the FastAPI asynchronous backend, React/TypeScript SOC dashboard, telemetry streaming pipelines, and interactive risk visualizers.")
    ]

    for idx, (name, col, role_desc) in enumerate(members):
        top_pos = Inches(1.55 + idx * 1.45)
        m_card = add_card(s12, Inches(6.6), top_pos, Inches(5.933), Inches(1.35), border_color=col)
        tf = m_card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.14)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = name
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = role_desc
        p2.font.size = Pt(9)
        p2.font.color.rgb = TEXT_BODY

    # Dedicated Bottom Full-Width Banner for Academic Institutions (Sleek, well-aligned)
    inst_banner = add_card(s12, Inches(0.8), Inches(6.0), Inches(11.733), Inches(0.95), bg_color=CARD_BG_ALT, border_color=CARD_BORDER)
    tf = inst_banner.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "ACADEMIC AFFILIATIONS & INSTITUTIONS:"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = CYAN_ACCENT
    p2 = tf.add_paragraph()
    p2.text = "• Angadi Institute of Technology and Management (AITM), Belagavi\n• Basaveshwar Engineering College (BEC), Bagalkote"
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = TEXT_HERO

    # Save outputs safely
    target_filename = "Root_Access_(3)_CH_AVL26.pptx"
    prs.save(target_filename)
    print(f"Successfully generated clean executive presentation:\n- {target_filename}")

if __name__ == "__main__":
    generate_deck()

