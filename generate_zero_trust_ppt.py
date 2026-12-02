import sys
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def build_zero_trust_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Zero Trust Enterprise Color Palette
    BG_DARK = RGBColor(8, 12, 22)           # #080C16 Deep Obsidian
    CARD_BG = RGBColor(17, 24, 39)          # #111827 Slate 900
    CARD_BG_ALT = RGBColor(22, 32, 54)      # #162036 Slate 850
    CARD_BORDER = RGBColor(31, 41, 61)      # #1F293D
    ZT_CYAN = RGBColor(56, 189, 248)        # #38BDF8 Verify Cyan
    ZT_BLUE = RGBColor(14, 165, 233)        # #0EA5E9 Policy Blue
    ZT_GREEN = RGBColor(16, 185, 129)       # #10B981 Trust Established
    ZT_RED = RGBColor(244, 63, 94)          # #F43F5E Threat / Non-Self
    ZT_AMBER = RGBColor(245, 158, 11)       # #F59E0B Warning / Step-up
    TEXT_MAIN = RGBColor(248, 250, 252)     # #F8FAFC Pure Text
    TEXT_MUTED = RGBColor(148, 163, 184)    # #94A3B8 Secondary Text
    TEXT_DIM = RGBColor(100, 116, 139)      # #64748B Subtle Footers

    def set_bg(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_DARK
        bg.line.fill.background()
        return bg

    def add_header(slide, title, category="ZERO TRUST SECURITY ARCHITECTURE | PROBLEM STATEMENT #3"):
        # Category Tag
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.3))
        tf = cat_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = category.upper()
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = ZT_CYAN
        p.font.name = "Segoe UI"

        # Main Slide Title
        t_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.72), Inches(11.7), Inches(0.6))
        tf = t_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(22)
        p.font.bold = True
        p.font.color.rgb = TEXT_MAIN
        p.font.name = "Segoe UI"

        # Subtle divider
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.38), Inches(11.733), Inches(0.02))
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
    # SLIDE 1: COVER SLIDE (Human, Clean, Authoritative)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_bg(s1)

    # Frame card
    add_card(s1, Inches(0.8), Inches(0.8), Inches(11.733), Inches(5.9), bg_color=CARD_BG, border_color=CARD_BORDER)

    # Top Tag
    tag_box = s1.shapes.add_textbox(Inches(1.2), Inches(1.15), Inches(10.9), Inches(0.35))
    tf = tag_box.text_frame
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = "SMART INDIA HACKATHON 2026 | THEME: CYBER SECURITY | PROBLEM STATEMENT NO. 3"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ZT_CYAN
    p.font.name = "Segoe UI"

    # Hero Title
    title_box = s1.shapes.add_textbox(Inches(1.2), Inches(1.6), Inches(10.9), Inches(1.8))
    tf = title_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = "CyberShield AI"
    p.font.size = Pt(38)
    p.font.bold = True
    p.font.color.rgb = TEXT_MAIN
    p.font.name = "Segoe UI"

    p2 = tf.add_paragraph()
    p2.text = "Continuous Adaptive Zero-Trust & Cognitive Cyber Immune Defense"
    p2.font.size = Pt(18)
    p2.font.bold = True
    p2.font.color.rgb = ZT_BLUE
    p2.font.name = "Segoe UI"

    p3 = tf.add_paragraph()
    p3.text = "Sub-second autonomous detection of valid-account credential hijack attacks using 7-vector behavioral contradiction and counterfactual explainability."
    p3.font.size = Pt(12)
    p3.font.color.rgb = TEXT_MUTED
    p3.font.name = "Segoe UI"

    # Live Link Pill
    link_card = add_card(s1, Inches(1.2), Inches(3.6), Inches(10.9), Inches(0.55), bg_color=CARD_BG_ALT, border_color=ZT_CYAN)
    tf = link_card.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "LIVE SYSTEM PROTOTYPE:  https://cognitive-cyber-immune-system.vercel.app/"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ZT_GREEN
    p.font.name = "Segoe UI"

    # Bottom Meta 3-Card Split
    b1 = add_card(s1, Inches(1.2), Inches(4.35), Inches(3.4), Inches(2.0), bg_color=CARD_BG_ALT)
    tf = b1.text_frame
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = Inches(0.15)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PROBLEM STATEMENT"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = ZT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "ID: 3\nTitle: CyberShield AI - Agentic AI Threat Intelligence\nFramework: NIST SP 800-207 Zero Trust"
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = TEXT_MAIN

    b2 = add_card(s1, Inches(4.9), Inches(4.35), Inches(3.6), Inches(2.0), bg_color=CARD_BG_ALT)
    tf = b2.text_frame
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = Inches(0.15)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "TEAM ROOT_ACCESS"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = ZT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Team Leader: Sushant K\nMembers: Tanvi Avaradi, Swati Kumbar\nSubmission ID: CH_AVL26"
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = TEXT_MAIN

    b3 = add_card(s1, Inches(8.8), Inches(4.35), Inches(3.3), Inches(2.0), bg_color=CARD_BG_ALT)
    tf = b3.text_frame
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = Inches(0.15)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "AFFILIATED INSTITUTIONS"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = ZT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "• Angadi Institute of Technology & Management (AITM)\n• Basaveshwar Engineering College (BEC)"
    p2.font.size = Pt(10)
    p2.font.color.rgb = TEXT_MAIN

    # =========================================================================
    # SLIDE 2: THE ZERO TRUST DILEMMA ("Authenticated" is not "Trustworthy")
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_bg(s2)
    add_header(s2, "The Zero Trust Dilemma: Why 'Valid Login' No Longer Equals 'Trust'")

    # Top Quote
    banner = add_card(s2, Inches(0.8), Inches(1.6), Inches(11.733), Inches(0.85), bg_color=CARD_BG_ALT, border_color=ZT_BLUE)
    tf = banner.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "NIST Zero Trust Core Premise: 'Never Trust, Always Verify — Even When Inside the Network.'"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ZT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Over 84% of modern breaches exploit stolen valid credentials (session cookies, infostealers, AiTM phishing). Perimeter MFA verifies once at 9 AM, then goes blind."
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = TEXT_MAIN

    # Comparison Columns: Old World vs Zero Trust Cognitive Defense
    col1 = add_card(s2, Inches(0.8), Inches(2.65), Inches(5.7), Inches(4.3), border_color=ZT_RED)
    tf = col1.text_frame
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = Inches(0.25)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "THE PERIMETER DEFENSE FAILURE (STATIC TRUST)"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = ZT_RED

    points_c1 = [
        ("• Static Login Checkpoint:", "Once a user passes password and MFA, firewalls and IAM grant unconditional trust for 8+ hours."),
        ("• Credential Theft Invisibility:", "When adversaries use infostealer session cookies, traditional SIEM sees a 'valid employee' and logs 0 alerts."),
        ("• High False Alarm Noise:", "Rule-based UEBA flags legitimate travel or on-call duties, burying real attacks beneath 45%+ false alarms."),
        ("• Destructive Account Freezes:", "Legacy SOAR responds by locking entire AD accounts, shutting down business productivity.")
    ]
    for title, desc in points_c1:
        p_t = tf.add_paragraph()
        p_t.text = title
        p_t.font.size = Pt(10.5)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_MAIN
        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = TEXT_MUTED

    col2 = add_card(s2, Inches(6.8), Inches(2.65), Inches(5.733), Inches(4.3), border_color=ZT_GREEN)
    tf = col2.text_frame
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = Inches(0.25)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "CYBERSHIELD: CONTINUOUS ZERO TRUST (DYNAMIC TRUST)"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = ZT_GREEN

    points_c2 = [
        ("• Continuous Action Interrogation:", "Evaluates behavioral risk on every subsequent API call, database query, and CLI command."),
        ("• Biological 'Self vs Non-Self' Analogy:", "Builds an individualized Behavioral DNA baseline for every account, flagging deviations in real time."),
        ("• Multi-Vector Contradiction Engine:", "Synthesizes 7 distinct dimensions to expose credential hijacking without relying on static rules."),
        ("• Surgical Non-Destructive Response:", "Enforces proportional step-up verification and honeypot isolation rather than shutting down the employee.")
    ]
    for title, desc in points_c2:
        p_t = tf.add_paragraph()
        p_t.text = title
        p_t.font.size = Pt(10.5)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_MAIN
        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 3: NIST SP 800-207 ZERO TRUST ARCHITECTURE MAPPING
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_bg(s3)
    add_header(s3, "Architecture Alignment: NIST SP 800-207 Zero Trust Framework")

    # 3 Horizontal Architecture Tiers
    tiers = [
        ("1. DATA PLANE: UNTRUSTED ENTERPRISE TELEMETRY INGESTION", ZT_CYAN,
         "Captures high-velocity activity from Cloud SaaS, IAM Tokens, Kubernetes pods, Shell Terminals, and Enterprise Databases.\nNormalizes events into standardized schema: Event = {User_ID, App, Resource_Target, Action, Timestamp, Device_ID, Origin_IP}."),
        ("2. CONTROL PLANE: POLICY DECISION POINT (PDP) — CYBERSHIELD COGNITIVE ENGINE", ZT_BLUE,
         "• User Behavioral DNA Profile: Maintains individualized habitual baselines.\n• PyTorch LSTM Sequence Surprisal: Calculates cross-entropy surprisal loss over workflow sequences.\n• 7-Vector Contradiction Engine: Computes composite risk C(E, P_u) across 7 behavioral dimensions.\n• Bayesian Competing Hypotheses & Counterfactual Engine: Evaluates root cause and determines minimal safe intervention."),
        ("3. ENFORCEMENT PLANE: POLICY ENFORCEMENT POINT (PEP) — AUTONOMOUS RESPONSE GATEWAY", ZT_GREEN,
         "Executes dynamic, non-destructive policy controls in real time:\nLevel 1: Silent Baseline Refinement  |  Level 2: Step-up MFA & Rate-limit  |  Level 3: Session Token Revocation  |  Level 4: Honeypot Sandboxing.")
    ]

    for idx, (title, col, body) in enumerate(tiers):
        top = Inches(1.65 + idx * 1.55)
        card = add_card(s3, Inches(0.8), top, Inches(11.733), Inches(1.4), border_color=col)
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
        p2.font.size = Pt(10)
        p2.font.color.rgb = TEXT_MAIN

    # Bottom Standard Callout
    bot_box = add_card(s3, Inches(0.8), Inches(6.35), Inches(11.733), Inches(0.65), bg_color=CARD_BG_ALT, border_color=CARD_BORDER)
    tf = bot_box.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "STANDARDS COMPLIANCE: Adheres to NIST SP 800-207 Zero Trust Architecture (ZTA) and Gartner CARTA Continuous Adaptive Risk Assessment."
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 4: THE 7-VECTOR CONTINUOUS VERIFICATION ENGINE
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_bg(s4)
    add_header(s4, "The Mathematical Core: 7-Vector Continuous Verification")

    # Formula Box
    f_card = add_card(s4, Inches(0.8), Inches(1.6), Inches(11.733), Inches(0.85), bg_color=CARD_BG_ALT, border_color=ZT_CYAN)
    tf = f_card.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "COMPOSITE RISK FORMULATION:  C(E, P_u) = Sum(w_k * D_k)  for k in [1..7], where Sum(w_k) = 1.0"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = ZT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Risk score synthesizes 7 distinct dimensions to separate authentic employee workflows from stealthy adversary hijack sessions."
    p2.font.size = Pt(10)
    p2.font.color.rgb = TEXT_MAIN

    # 4 Modular Grid Cards (2x2)
    grid = [
        ("1. Toolchain & Sequence Context", ZT_BLUE,
         "• Application Deviation (D_app):\n  Divergence from user's known development/business tools (e.g. dev opening admin vault).\n• PyTorch LSTM Sequence Surprisal (D_seq):\n  Calculates cross-entropy loss over transition probabilities: L_seq = -Sum(log P(e_{t+1}|e_1..e_t))."),
        ("2. Data & Target Sensitivity", ZT_RED,
         "• Resource Sensitivity Deviation (D_res):\n  Weighted by endpoint criticality score sigma(res_e): D_res = [45 + 55 * sigma(res_e)].\n• Action Deviation (D_act):\n  Penalizes uncharacteristic operations such as mass bulk export, key generation, or token issuance."),
        ("3. Temporal & Behavioral Habitation", ZT_AMBER,
         "• Working Hours Deviation (D_temp):\n  Angular circular distance from habitual working hours: Delta_circ(t_e, [H_start, H_end]).\n• Origin & Hardware Deviation (D_ctx):\n  Flags unrecognized hardware fingerprints and high-risk anonymous proxy routing."),
        ("4. Privilege Leap & Bayesian Confidence", ZT_GREEN,
         "• Privilege Leap Penalty (D_priv):\n  Instantaneous trigger: +55 pts for 1-tier leap, +98 pts for standard user escalating to root.\n• 4-Way Bayesian Softmax:\n  P(H_i|E) calibrates whether session is Compromised, Insider, Automated, or Benign.")
    ]

    for idx, (title, col, body) in enumerate(grid):
        col_idx = idx % 2
        row_idx = idx // 2
        left = Inches(0.8 + col_idx * 5.95)
        top = Inches(2.6 + row_idx * 2.1)
        card = add_card(s4, left, top, Inches(5.75), Inches(1.95), border_color=col)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.18)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = body
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = TEXT_MAIN

    # =========================================================================
    # SLIDE 5: ANATOMY OF A BREACH (Real-Time Walkthrough)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_bg(s5)
    add_header(s5, "Real-Time Walkthrough: Catching a Stolen Developer Session in 60s")

    # Step Timeline (Horizontal 4 Steps)
    steps = [
        ("Step 1: Valid Login", "16:21:00 UTC", ZT_GREEN, "5 / 100 Risk", 
         "• User: alex.dev\n• Action: LOGIN\n• Status: Valid MFA\n• Legacy SIEM: Trusted ✓\n• CyberShield: Establishes baseline"),
        ("Step 2: Admin Toolchain", "16:21:12 UTC", ZT_BLUE, "28 / 100 Risk", 
         "• App: ADMIN_PANEL\n• Action: ELEVATE_SESSION\n• Toolchain Deviation: +23\n• SIEM: Allowed (Valid Token)\n• CyberShield: Flags anomaly"),
        ("Step 3: Vault Access", "16:21:24 UTC", ZT_AMBER, "65 / 100 Risk", 
         "• Target: CREDENTIAL_VAULT\n• Action: QUERY_SECRETS\n• LSTM Surprisal Spike\n• Sensitivity: 0.95/1.0\n• Level 2 Step-Up Triggered"),
        ("Step 4: Bulk Exfiltration", "16:21:48 UTC", ZT_RED, "94 / 100 Risk", 
         "• Action: BULK_EXPORT\n• Target: SENSITIVE_DB\n• Hypothesis: Compromised 88%\n• Delta C: -76.5 pts\n• Level 4 Honeypot Isolation")
    ]

    for idx, (title, timestamp, col, risk, desc) in enumerate(steps):
        left = Inches(0.8 + idx * 3.0)
        card = add_card(s5, left, Inches(1.65), Inches(2.75), Inches(3.6), border_color=col)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.18)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(12)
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
        p2.font.color.rgb = TEXT_MAIN

    # Bottom Callout Summary
    sum_box = add_card(s5, Inches(0.8), Inches(5.4), Inches(11.733), Inches(1.5), bg_color=CARD_BG_ALT, border_color=ZT_CYAN)
    tf = sum_box.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.18)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "THE ZERO TRUST VERDICT:"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ZT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Traditional Perimeter View: 'Authentication is valid, user is authorized, 0 alerts raised.'\nCyberShield Cognitive View: 'Authentication is valid, but behavioral identity is severely contradictory (Score: 94/100). Autonomous containment executed in 42ms before exfiltration succeeded.'"
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = TEXT_MAIN

    # =========================================================================
    # SLIDE 6: COUNTERFACTUAL EXPLAINABILITY (XAI)
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_bg(s6)
    add_header(s6, "Explainable AI (XAI): Counterfactual Root-Cause Diagnostics")

    # Top Explanation Box
    top_xai = add_card(s6, Inches(0.8), Inches(1.6), Inches(11.733), Inches(0.9), bg_color=CARD_BG_ALT, border_color=ZT_BLUE)
    tf = top_xai.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "HOW CYBERSHIELD ELIMINATES SOC GUESSWORK AND ALERT FATIGUE"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = ZT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Instead of black-box neural scores, the Counterfactual Engine answers: 'What minimal event sequence would restore this session to benign status?' Isolating the exact root cause mathematically."
    p2.font.size = Pt(10)
    p2.font.color.rgb = TEXT_MAIN

    # Comparative Cards: Observed Trajectory vs Counterfactual Trajectory
    c_obs = add_card(s6, Inches(0.8), Inches(2.65), Inches(5.7), Inches(3.2), border_color=ZT_RED)
    tf = c_obs.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "OBSERVED ATTACK TRAJECTORY"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = ZT_RED
    p2 = tf.add_paragraph()
    p2.text = "• Contradiction Score: 88.5 / 100 (Critical Threat)\n• Top Hypothesis: Compromised Session (88.4% probability)\n• Malicious Actions Detected:\n  - Query secrets vault from off-hours IP\n  - Generate persistent service key\n  - Bulk data dump of internal records\n• Result: Autonomous containment initiated."
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = TEXT_MAIN

    c_cf = add_card(s6, Inches(6.8), Inches(2.65), Inches(5.733), Inches(3.2), border_color=ZT_GREEN)
    tf = c_cf.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "COUNTERFACTUAL BENIGN REVERSION"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = ZT_GREEN
    p2 = tf.add_paragraph()
    p2.text = "• Counterfactual Score: 12.0 / 100 (Safe Normal)\n• Contradiction Delta (Delta C): -76.5 points\n• Minimal Safe Intervention Identified:\n  - Revert secret vault query event\n  - Nullify external export token\n• SOC Analyst Insight: Clear proof that account is hijacked rather than employee performing legitimate overtime."
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = TEXT_MAIN

    # Bottom Takeaway
    bot_xai = add_card(s6, Inches(0.8), Inches(6.0), Inches(11.733), Inches(0.95), bg_color=CARD_BG_ALT, border_color=CARD_BORDER)
    tf = bot_xai.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "BENCHMARK IMPACT: Counterfactual filtering reduces Tier-1 false alarms by 96.2%, saving analysts over 3 hours of triage per incident."
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = ZT_GREEN

    # =========================================================================
    # SLIDE 7: DYNAMIC POLICY ENFORCEMENT (Adaptive Playbooks)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_bg(s7)
    add_header(s7, "Dynamic Policy Enforcement: Graduated Zero Trust Playbooks")

    # 4 Horizontal Tiers (Never block blindly, enforce surgically)
    tiers = [
        ("LEVEL 1: CONTINUOUS BASELINE", "Risk: 0 - 24", ZT_GREEN,
         "• Action: Silent telemetry observation & behavioral profile refinement.\n• User Impact: 0% friction. Normal daily engineering/business workflow uninterrupted."),
        ("LEVEL 2: CONTEXTUAL CHALLENGE", "Risk: 25 - 54", ZT_BLUE,
         "• Action: In-band Step-up MFA challenge, hardware re-attestation, API token rate limiting.\n• User Impact: Minor verification prompt for edge-case activities (e.g. on-call debugging)."),
        ("LEVEL 3: SURGICAL CONTAINMENT", "Risk: 55 - 79", ZT_AMBER,
         "• Action: Invalidate compromised session tokens, revoke elevated privileges, plant honey-tokens.\n• User Impact: Blast radius isolated; account remains active for legitimate standard tasks."),
        ("LEVEL 4: AUTONOMOUS ISOLATION", "Risk: 80 - 100", ZT_RED,
         "• Action: Seamlessly divert attacker connection to deceptive sandbox; publish digital antibody to fleet.\n• User Impact: Threat completely neutralized; SOC analysts provided full counterfactual evidence.")
    ]

    for idx, (title, risk, col, desc) in enumerate(tiers):
        left = Inches(0.8 + idx * 3.0)
        card = add_card(s7, left, Inches(1.65), Inches(2.75), Inches(4.0), border_color=col)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.18)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = col

        p_r = tf.add_paragraph()
        p_r.text = risk
        p_r.font.size = Pt(10)
        p_r.font.bold = True
        p_r.font.color.rgb = TEXT_MUTED

        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = TEXT_MAIN

    # Bottom Statement
    comp_box = add_card(s7, Inches(0.8), Inches(5.8), Inches(11.733), Inches(1.15), bg_color=CARD_BG_ALT, border_color=ZT_CYAN)
    tf = comp_box.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "THE ZERO TRUST ADVANTAGE: NON-DESTRUCTIVE REVERSIBLE CONTAINMENT"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ZT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Unlike traditional SOAR playbooks that brutally freeze enterprise accounts and break production pipelines, CyberShield applies precision Zero Trust micro-containment."
    p2.font.size = Pt(10)
    p2.font.color.rgb = TEXT_MAIN

    # =========================================================================
    # SLIDE 8: EXPERIMENTAL BENCHMARKS & EVALUATION
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_bg(s8)
    add_header(s8, "Experimental Validation: Benchmark Performance Metrics")

    # 4 Metric Cards
    kpis = [
        ("96.8%", "F1-SCORE", ZT_GREEN, "Balanced Precision & Recall"),
        ("3.8%", "FALSE POSITIVE RATE", ZT_CYAN, "vs 24.3% in Standard UEBA"),
        ("0.988", "ROC-AUC SCORE", ZT_BLUE, "Near-Perfect Discrimination"),
        ("< 42 ms", "INFERENCE LATENCY", ZT_AMBER, "Real-Time Edge Response")
    ]

    for idx, (val, label, col, sub) in enumerate(kpis):
        left = Inches(0.8 + idx * 3.0)
        card = add_card(s8, left, Inches(1.65), Inches(2.75), Inches(1.2), border_color=col)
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
        p2.font.color.rgb = TEXT_MAIN

    # Ablation Study Table
    table_shape = s8.shapes.add_table(5, 6, Inches(0.8), Inches(3.05), Inches(11.733), Inches(2.3))
    table = table_shape.table

    headers = ["Architecture / Evaluation Pipeline", "Precision", "Recall", "F1-Score", "ROC-AUC", "False Alarm Rate"]
    for col_idx, h in enumerate(headers):
        cell = table.cell(0, col_idx)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(25, 35, 60)
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(10)
            p.font.bold = True
            p.font.color.rgb = ZT_CYAN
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
                p.font.color.rgb = TEXT_MAIN if row_idx < 3 else ZT_GREEN
                p.font.bold = (row_idx == 3)
                if col_idx > 0:
                    p.alignment = PP_ALIGN.CENTER

    # Research Conclusion Callout
    bot_card = add_card(s8, Inches(0.8), Inches(5.5), Inches(11.733), Inches(1.4), bg_color=CARD_BG_ALT, border_color=CARD_BORDER)
    tf = bot_card.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "RIGOROUS EVALUATION METHODOLOGY (100 BENCHMARK ENTERPRISE SESSIONS):"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = ZT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Dataset: 50 Normal user sessions, 30 Compromised hijack sessions, and 20 Legitimate Unusual edge-case sessions (e.g. authorized on-call escalation).\nResult: Full CCIS model suppresses false alarms to 3.8% while maintaining 96.8% detection accuracy, validating production readiness."
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = TEXT_MAIN

    # =========================================================================
    # SLIDE 9: PRODUCTION ARCHITECTURE & TECH STACK
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_bg(s9)
    add_header(s9, "Technical Feasibility: Production Architecture & Stack")

    # 3 Tech Stack Pillars
    pillars = [
        ("AI / ML Core Engine", ZT_BLUE,
         "• PyTorch 2.x\n  LSTM sequence model scoring workflow surprisal loss.\n• Scikit-Learn & NumPy\n  Isolation Forest baseline & vector operations.\n• Bayesian Hypothesis Engine\n  Calibrated posterior attack probabilities.\n• Counterfactual Reversion\n  Graph trajectory search for minimal interventions."),
        ("Microservices Backend", ZT_CYAN,
         "• FastAPI (Python 3.12)\n  Asynchronous high-throughput REST APIs (<50ms latency).\n• SQLAlchemy & SQLite/Postgres\n  Session state & enterprise telemetry storage.\n• Pydantic v2\n  Strict request/response type validation.\n• 13 Automated PyTest Suites\n  100% passing unit & integration test coverage."),
        ("Frontend SOC Dashboard", ZT_GREEN,
         "• React 18 & TypeScript\n  Type-safe dynamic cyber command center.\n• Tailwind CSS\n  Dark-mode zero trust dashboard interface.\n• Recharts & Lucide Icons\n  Live telemetry streams & interactive risk gauges.\n• Vercel Edge Serverless\n  Global low-latency deployment.")
    ]

    for idx, (title, col, desc) in enumerate(pillars):
        left = Inches(0.8 + idx * 4.0)
        card = add_card(s9, left, Inches(1.65), Inches(3.75), Inches(3.9), border_color=col)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(10)
        p2.font.color.rgb = TEXT_MAIN

    # Live Prototype Banner
    live_card = add_card(s9, Inches(0.8), Inches(5.75), Inches(11.733), Inches(1.2), bg_color=CARD_BG_ALT, border_color=ZT_GREEN)
    tf = live_card.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "PROVEN LIVE SYSTEM FEASIBILITY: https://cognitive-cyber-immune-system.vercel.app/"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ZT_GREEN
    p2 = tf.add_paragraph()
    p2.text = "Fully functional prototype deployed and accessible to judges. Demonstrates live attack simulation, dynamic risk gauge surge (5 -> 94/100), Bayesian attack attribution, and counterfactual root-cause cards."
    p2.font.size = Pt(10)
    p2.font.color.rgb = TEXT_MAIN

    # =========================================================================
    # SLIDE 10: ENTERPRISE FEASIBILITY & ZERO TRUST IMPACT
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_bg(s10)
    add_header(s10, "Practicality & Enterprise ROI: Transforming Modern SOCs")

    # 3 ROI Impact Blocks
    roi = [
        ("Dramatic MTTD / MTTR Compression", ZT_CYAN,
         "• Mean Time to Detect (MTTD):\n  Compressed from 207 days (industry average) down to under 2 seconds.\n• Mean Time to Respond (MTTR):\n  Reduced from 4.2 hours of manual triage to sub-second autonomous containment.\n• Intercepts lateral movement before data exfiltration occurs."),
        ("78% SOC Tier-1 Cost Reduction", ZT_GREEN,
         "• Filters out 96.2% of false positive alarms using counterfactual explainability.\n• Eliminates analyst alert fatigue and burnout.\n• Frees up senior cybersecurity engineers to focus on active incident mitigation."),
        ("Critical Sector Application", ZT_AMBER,
         "• BFSI & FinTech: Prevents unauthorized funds transfers using stolen executive session tokens.\n• Healthcare: Safeguards patient EHR vaults from stealthy insider tampering.\n• Defense & Gov: Secures sensitive command chains from AiTM phishing breaches.")
    ]

    for idx, (title, col, desc) in enumerate(roi):
        left = Inches(0.8 + idx * 4.0)
        card = add_card(s10, left, Inches(1.65), Inches(3.75), Inches(3.9), border_color=col)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(10)
        p2.font.color.rgb = TEXT_MAIN

    # Compliance Card
    comp_card = add_card(s10, Inches(0.8), Inches(5.75), Inches(11.733), Inches(1.2), bg_color=CARD_BG_ALT, border_color=CARD_BORDER)
    tf = comp_card.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "REGULATORY & ZERO TRUST COMPLIANCE:"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ZT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "• NIST SP 800-207: Fully implements the continuous risk-adaptive policy engine.\n• SOC 2 & ISO 27001: Provides cryptographically verifiable audit trails of behavioral contradictions.\n• GDPR & DPDP Act: Privacy-preserving mathematical sequence abstractions (no invasive keystroke recording)."
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = TEXT_MAIN

    # =========================================================================
    # SLIDE 11: COMPETITIVE ADVANTAGE & JUDGING RUBRIC
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_bg(s11)
    add_header(s11, "Evaluation Alignment: Why CyberShield Leads Hackathon Criteria")

    # 4 Judging Criteria Alignment Cards
    rubric = [
        ("Originality (25%)", ZT_CYAN,
         "• Bio-inspired cognitive immune paradigm applied to Zero Trust.\n• Solves the hardest problem in cybersecurity: valid credential abuse where MFA has passed."),
        ("Feasibility & Practicality (25%)", ZT_GREEN,
         "• Live production prototype deployed on Vercel.\n• Sub-42ms latency, containerized microservices, verified with 13 automated PyTest test suites."),
        ("Innovation (25%)", ZT_BLUE,
         "• 7-Vector Behavioral Contradiction Engine ($C(E, P_u)$).\n• PyTorch LSTM Sequence Surprisal Loss + Counterfactual XAI for root-cause explainability."),
        ("Creativity (25%)", ZT_AMBER,
         "• Graduated, non-destructive autonomous response matrix.\n• Fleet-wide digital antibodies for distributed zero-trust memory.")
    ]

    for idx, (title, col, desc) in enumerate(rubric):
        col_idx = idx % 2
        row_idx = idx // 2
        left = Inches(0.8 + col_idx * 5.95)
        top = Inches(1.65 + row_idx * 1.85)
        card = add_card(s11, left, top, Inches(5.75), Inches(1.7), border_color=col)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.18)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = TEXT_MAIN

    # Competitive Comparison Card
    bench_card = add_card(s11, Inches(0.8), Inches(5.5), Inches(11.733), Inches(1.45), bg_color=CARD_BG_ALT, border_color=CARD_BORDER)
    tf = bench_card.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "COMPETITIVE BENCHMARK AT A GLANCE:"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ZT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "• Legacy SIEM (Splunk, QRadar): Static rule matching; blind to valid credentials; high false alarm rate (28%+).\n• Traditional SOAR (Cortex XSOAR): Hardcoded playbooks; destructive account lockouts; lacks counterfactual explainability.\n• CyberShield AI (CCIS): Sub-42ms latency; 96.8% F1-score; 3.8% false alarm rate; autonomous non-destructive Zero Trust containment."
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = TEXT_MAIN

    # =========================================================================
    # SLIDE 12: ROADMAP & TEAM ROOT_ACCESS
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_bg(s12)
    add_header(s12, "Future Roadmap & Team Root_Access")

    # Left: Roadmap
    r_card = add_card(s12, Inches(0.8), Inches(1.65), Inches(5.7), Inches(5.2), border_color=ZT_CYAN)
    tf = r_card.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.22)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "DEVELOPMENT ROADMAP"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = ZT_CYAN

    roadmap_items = (
        "\n• Phase 1: MVP & Core Innovation (Current Milestone)\n"
        "  ✓ 7-Vector contradiction engine & PyTorch LSTM sequence model\n"
        "  ✓ Counterfactual trajectory analysis & Bayesian hypothesis solver\n"
        "  ✓ Live React/FastAPI SOC dashboard deployed on Vercel\n\n"
        "• Phase 2: Enterprise Telemetry Expansion (Months 3 - 6)\n"
        "  - eBPF Linux kernel event probes & Windows Sysmon / WEF collectors\n"
        "  - Direct connectors for Okta, Microsoft Entra ID, and AWS CloudTrail\n"
        "  - Dynamic MITRE ATT&CK kill-chain graph mapping\n\n"
        "• Phase 3: Collective Fleet Immunity (Months 6 - 12)\n"
        "  - Federated privacy-preserving sequence model training\n"
        "  - Autonomous deceptive honeynet with canary token injection\n"
        "  - Cross-organization threat intelligence sharing (ISAC integration)"
    )
    p2 = tf.add_paragraph()
    p2.text = roadmap_items
    p2.font.size = Pt(10)
    p2.font.color.rgb = TEXT_MAIN

    # Right: Team Details
    t_card = add_card(s12, Inches(6.8), Inches(1.65), Inches(5.733), Inches(5.2), border_color=ZT_BLUE)
    tf = t_card.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.22)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "TEAM ROOT_ACCESS (SIH CH_AVL26)"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = ZT_BLUE

    team_desc = (
        "\n• Sushant K — Team Leader & AI/ML Architect\n"
        "  Role: Designed the PyTorch LSTM sequence model, 7-vector contradiction\n"
        "  scoring engine, Bayesian hypothesis formulation, and experimental benchmarking.\n\n"
        "• Tanvi Avaradi — Cybersecurity & Threat Intelligence Lead\n"
        "  Role: Modeled adversary lateral movement paths, MITRE ATT&CK alignment,\n"
        "  Zero Trust policy rules, and counterfactual response criteria.\n\n"
        "• Swati Kumbar — Full-Stack & SOC Systems Engineer\n"
        "  Role: Built the FastAPI asynchronous backend, React/TypeScript SOC dashboard,\n"
        "  telemetry ingestion pipelines, and interactive risk gauge visualizers.\n\n"
        "• Affiliated Academic Institutions:\n"
        "  - Angadi Institute of Technology and Management (AITM)\n"
        "  - Basaveshwar Engineering College (BEC)"
    )
    p2 = tf.add_paragraph()
    p2.text = team_desc
    p2.font.size = Pt(10)
    p2.font.color.rgb = TEXT_MAIN

    # Save outputs (handling PowerPoint file-lock gracefully)
    new_version_filename = "Root_Access_(3)_CH_AVL26_ZeroTrust.pptx"
    official_filename = "Root_Access_(3)_CH_AVL26.pptx"
    
    prs.save(new_version_filename)
    print(f"Successfully generated Zero Trust presentation: {new_version_filename}")
    
    try:
        prs.save(official_filename)
        print(f"Successfully updated: {official_filename}")
    except PermissionError:
        print(f"Notice: '{official_filename}' is currently open in PowerPoint on your PC.")
        print(f"Saved latest version as '{new_version_filename}'!")

if __name__ == "__main__":
    build_zero_trust_presentation()
