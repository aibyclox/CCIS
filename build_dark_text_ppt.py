import sys
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def build_dark_text_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # =========================================================================
    # HIGH-CONTRAST ULTRA-VISIBLE CYBERSECURITY THEME
    # Crisp Light Canvas (#F1F5F9) + Pure White Cards (#FFFFFF)
    # ULTRA-DARK FONT COLORS: Jet Black (#000000) & Deep Charcoal (#0F172A)
    # =========================================================================
    BG_CYBER = RGBColor(241, 245, 249)        # #F1F5F9 Clean Technical Canvas
    
    # Cards / Surfaces
    CARD_WHITE = RGBColor(255, 255, 255)      # #FFFFFF Pure White
    CARD_BLUE_TINT = RGBColor(238, 246, 255)  # #EEF6FF Soft Blue Surface
    CARD_GREEN_TINT = RGBColor(236, 253, 245) # #ECFDF5 Soft Green Surface
    CARD_RED_TINT = RGBColor(254, 242, 242)   # #FEF2F2 Soft Red Surface
    CARD_AMBER_TINT = RGBColor(254, 243, 199) # #FEF3C7 Soft Amber Surface
    
    # Borders
    BORDER_DEFAULT = RGBColor(203, 213, 225)  # #CBD5E1 Clean Sharp Border
    BORDER_BLUE = RGBColor(147, 197, 253)     # #93C5FD
    BORDER_GREEN = RGBColor(134, 239, 172)    # #86EFAC
    BORDER_RED = RGBColor(252, 165, 165)      # #FCA5A5
    BORDER_AMBER = RGBColor(252, 211, 77)     # #FCD34D

    # ULTRA-DARK HIGH CONTRAST TEXT COLORS (100% Readable)
    TEXT_BLACK = RGBColor(0, 0, 0)            # #000000 Solid Jet Black (Titles & Key Terms)
    TEXT_DARK = RGBColor(15, 23, 42)          # #0F172A Deep Charcoal Navy (Body Text)
    TEXT_DARK_SLATE = RGBColor(30, 41, 59)    # #1E293B High-Contrast Descriptions
    
    # Dark Thematic Accents for Headings (Never washed out)
    DARK_BLUE = RGBColor(2, 90, 160)          # #025AA0 Strong Cyber Blue
    DARK_GREEN = RGBColor(4, 120, 87)         # #047857 Deep Forest Green
    DARK_RED = RGBColor(185, 28, 28)          # #B91C1C Deep Alert Crimson
    DARK_AMBER = RGBColor(180, 83, 9)         # #B45309 Deep Warning Amber

    def set_slide_bg(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_CYBER
        bg.line.fill.background()
        return bg

    def add_header(slide, title, category="COGNITIVE CYBER IMMUNE SYSTEM (CCIS) | PROBLEM STATEMENT #3"):
        # Category Pill Badge
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.38), Inches(5.6), Inches(0.34))
        badge.fill.solid()
        badge.fill.fore_color.rgb = CARD_BLUE_TINT
        badge.line.color.rgb = BORDER_BLUE
        badge.line.width = Pt(1)
        tf = badge.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = category.upper()
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = DARK_BLUE
        p.font.name = "Segoe UI"
        p.alignment = PP_ALIGN.CENTER

        # Slide Title in Solid Jet Black
        t_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.76), Inches(11.733), Inches(0.55))
        tf = t_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(23)
        p.font.bold = True
        p.font.color.rgb = TEXT_BLACK
        p.font.name = "Segoe UI"

        # Accent Rule
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.36), Inches(11.733), Inches(0.025))
        line.fill.solid()
        line.fill.fore_color.rgb = DARK_BLUE
        line.line.fill.background()

    def add_card(slide, left, top, width, height, bg_color=CARD_WHITE, border_color=BORDER_DEFAULT):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        if border_color:
            card.line.color.rgb = border_color
            card.line.width = Pt(1.2)
        else:
            card.line.fill.background()
        return card

    # =========================================================================
    # SLIDE 1: COVER SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s1)

    # Frame Container
    add_card(s1, Inches(0.8), Inches(0.7), Inches(11.733), Inches(6.1), bg_color=CARD_WHITE, border_color=BORDER_DEFAULT)

    tag_box = s1.shapes.add_textbox(Inches(1.2), Inches(0.95), Inches(10.9), Inches(0.3))
    tf = tag_box.text_frame
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = "CYBERSECURITY INNOVATION | PROBLEM STATEMENT NO. 3"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE
    p.font.name = "Segoe UI"

    title_box = s1.shapes.add_textbox(Inches(1.2), Inches(1.3), Inches(10.9), Inches(1.8))
    tf = title_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = "Cognitive Cyber Immune System (CCIS)"
    p.font.size = Pt(34)
    p.font.bold = True
    p.font.color.rgb = TEXT_BLACK
    p.font.name = "Segoe UI"

    p2 = tf.add_paragraph()
    p2.text = "AI-Based Behavioral Contradiction Detection & Counterfactual Threat Reasoning for Valid-Account Attacks"
    p2.font.size = Pt(15.5)
    p2.font.bold = True
    p2.font.color.rgb = DARK_BLUE
    p2.font.name = "Segoe UI"

    p3 = tf.add_paragraph()
    p3.text = "Core Idea: CCIS learns how a user normally behaves digitally and detects account compromise by identifying contradictions between established behavioral patterns and observed action sequences."
    p3.font.size = Pt(11.5)
    p3.font.color.rgb = TEXT_DARK
    p3.font.name = "Segoe UI"

    # Problem Statement Card
    ps_card = add_card(s1, Inches(1.2), Inches(3.25), Inches(10.9), Inches(1.45), bg_color=CARD_BLUE_TINT, border_color=BORDER_BLUE)
    tf = ps_card.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.18)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PROBLEM STATEMENT NO. 3 — OFFICIAL SUBMISSION SCOPE"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE
    p.font.name = "Segoe UI"

    p2 = tf.add_paragraph()
    p2.text = "CyberShield AI: Agentic AI-Based Predictive Cyber Threat Intelligence & Autonomous Incident Response"
    p2.font.size = Pt(12)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_BLACK

    p3 = tf.add_paragraph()
    p3.text = "Defending enterprise environments against adversaries using Valid Accounts (MITRE ATT&CK T1078) to bypass boundary authentication, requiring sequence-aware behavioral contradiction detection and explainable counterfactual reasoning."
    p3.font.size = Pt(10.5)
    p3.font.color.rgb = TEXT_DARK

    # Team & Institution Cards
    team_card = add_card(s1, Inches(1.2), Inches(4.85), Inches(5.35), Inches(1.65), bg_color=CARD_WHITE, border_color=BORDER_DEFAULT)
    tf = team_card.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.18)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "TEAM ROOT_ACCESS (CH_AVL26)"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE
    p2 = tf.add_paragraph()
    p2.text = "• Team Leader: Sushant K (AI/ML Architect)\n• Member 1: Tanvi Avaradi (Threat Intelligence Lead)\n• Member 2: Swati Kumbar (Full-Stack SOC Engineer)"
    p2.font.size = Pt(10.5)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_BLACK

    inst_card = add_card(s1, Inches(6.75), Inches(4.85), Inches(5.35), Inches(1.65), bg_color=CARD_WHITE, border_color=BORDER_DEFAULT)
    tf = inst_card.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.18)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "AFFILIATED INSTITUTIONS"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE
    p2 = tf.add_paragraph()
    p2.text = "• Angadi Institute of Technology and Management (AITM), Belagavi\n• Basaveshwar Engineering College (BEC), Bagalkote\nDepartment of Computer Science & Engineering"
    p2.font.size = Pt(10.5)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_BLACK

    # =========================================================================
    # SLIDE 2: PROBLEM STATEMENT & MITRE ATT&CK T1078
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s2)
    add_header(s2, "Problem Statement: The Blind Spot of Valid Accounts (T1078)")

    top_q = add_card(s2, Inches(0.8), Inches(1.55), Inches(11.733), Inches(0.85), bg_color=CARD_RED_TINT, border_color=BORDER_RED)
    tf = top_q.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "THE FUNDAMENTAL CYBERSECURITY QUESTION:"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = DARK_RED
    p2 = tf.add_paragraph()
    p2.text = "\"Can we determine whether an authenticated session is actually behaving like its legitimate user?\""
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_BLACK

    col1 = add_card(s2, Inches(0.8), Inches(2.55), Inches(5.7), Inches(4.45), bg_color=CARD_WHITE, border_color=BORDER_DEFAULT)
    tf = col1.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.22)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "TRADITIONAL DEFENSES FOCUS ON BOUNDARY INDICATORS"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    items1 = [
        ("• Static Perimeter Indicators:", "IP addresses, malware signatures, and known blacklist domains."),
        ("• Failed Authentication Flags:", "Detecting brute-force attempts or failed MFA tokens."),
        ("• Isolated Event Triggers:", "Flagging a single unusual off-hours login or strange port access."),
        ("• The Fatal Flaw:", "When an attacker obtains valid credentials (infostealers, session cookies, phishing), ALL traditional boundary indicators pass normally.")
    ]
    for h, b in items1:
        p_h = tf.add_paragraph()
        p_h.text = h
        p_h.font.size = Pt(10.5)
        p_h.font.bold = True
        p_h.font.color.rgb = TEXT_BLACK
        p_b = tf.add_paragraph()
        p_b.text = b
        p_b.font.size = Pt(10)
        p_b.font.color.rgb = TEXT_DARK_SLATE

    col2 = add_card(s2, Inches(6.8), Inches(2.55), Inches(5.733), Inches(4.45), bg_color=CARD_WHITE, border_color=BORDER_RED)
    tf = col2.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.22)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "MITRE ATT&CK T1078: VALID ACCOUNTS REALITY"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = DARK_RED

    items2 = [
        ("• Adversary Technique T1078:", "Attackers explicitly use Valid Accounts for initial access, persistence, privilege escalation, and defense evasion."),
        ("• Legitimate Interface Abuse:", "Adversaries operate through normal tools (admin portals, APIs, database consoles) without triggering exploit alarms."),
        ("• The 'Ordinary-Looking' Attacker:", "Recent industry studies confirm that the most dangerous attackers look completely ordinary at the authentication gate."),
        ("• The CCIS Paradigm Shift:", "Studies behavior over time and in sequence, rather than judging isolated events at login.")
    ]
    for h, b in items2:
        p_h = tf.add_paragraph()
        p_h.text = h
        p_h.font.size = Pt(10.5)
        p_h.font.bold = True
        p_h.font.color.rgb = TEXT_BLACK
        p_b = tf.add_paragraph()
        p_b.text = b
        p_b.font.size = Pt(10)
        p_b.font.color.rgb = TEXT_DARK_SLATE

    # =========================================================================
    # SLIDE 3: RESEARCH GAP & THE "NORMAL-LOOKING" ATTACK TRAP
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s3)
    add_header(s3, "Research Gap: Why Event-Level Anomaly Detection Fails")

    seq_box = add_card(s3, Inches(0.8), Inches(1.55), Inches(11.733), Inches(1.3), bg_color=CARD_AMBER_TINT, border_color=BORDER_AMBER)
    tf = seq_box.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.18)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "THE 'EVERY EVENT IS BENIGN' TRAP:"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = DARK_AMBER
    p2 = tf.add_paragraph()
    p2.text = "Successful Login (Normal) → Normal File Access (Normal) → Normal API Token Creation (Normal) → Normal Data Download (Normal)"
    p2.font.size = Pt(12)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_BLACK
    p3 = tf.add_paragraph()
    p3.text = "Each event individually may be 100% legitimate. But their combination and sequential order is highly contradictory for that specific user."
    p3.font.size = Pt(10.5)
    p3.font.color.rgb = TEXT_DARK

    gaps = [
        ("The Reasoning Layer Gap", DARK_BLUE,
         "• Current SIEM/UEBA flags single unusual events (e.g. login from home at 11 PM) producing 45%+ false alarms.\n• They lack a cognitive reasoning layer that understands multi-step workflow transitions over time."),
        ("Contextual Blindness", DARK_AMBER,
         "• Standard tools do not contextualize actions against the user's specific role habits (tools, resources, normal sequence pathways).\n• Cannot distinguish between authorized overtime and adversary credential abuse."),
        ("Black-Box Anomaly Flags", DARK_RED,
         "• Existing ML models output a raw probability (e.g. 'Anomaly: 87%') with zero explainability.\n• SOC analysts cannot determine what causal action triggered the flag or what remediation is appropriate.")
    ]

    for idx, (title, col, body) in enumerate(gaps):
        left = Inches(0.8 + idx * 4.0)
        card = add_card(s3, left, Inches(3.0), Inches(3.75), Inches(4.0), bg_color=CARD_WHITE, border_color=BORDER_DEFAULT)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(12.5)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = body
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 4: PROPOSED SOLUTION & BEHAVIORAL DNA
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s4)
    add_header(s4, "Proposed Solution: Dynamic Behavioral DNA Profile")

    banner = add_card(s4, Inches(0.8), Inches(1.55), Inches(11.733), Inches(0.85), bg_color=CARD_GREEN_TINT, border_color=BORDER_GREEN)
    tf = banner.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "CORE PARADIGM: CONTINUOUSLY UPDATED BEHAVIORAL DNA"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = DARK_GREEN
    p2 = tf.add_paragraph()
    p2.text = "CCIS constructs and continuously updates an individualized Behavioral DNA baseline for every user, evaluating new sessions against expected historical behavior."
    p2.font.size = Pt(10.5)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_BLACK

    dna_dims = [
        ("WHEN (Habitual Timing)", "Typical working hours window (e.g., 08:30–18:00), circular distance shifts, and activity velocity over time.", DARK_BLUE),
        ("WHERE (Network & Location)", "Known endpoint origins, habitual internal subnets, hardware IDs, and geographic plausibility checks.", DARK_BLUE),
        ("WHAT (Resource Access)", "Typical database tables, project repositories, documentation portals, and sensitivity levels of targets.", DARK_AMBER),
        ("HOW (Application Interaction)", "Habitual software tools (e.g., VS Code, Git CLI, Jira, Terminal) vs unauthorized admin panels.", DARK_BLUE),
        ("ORDER (Action Sequence Pathways)", "Canonical Markov transitions: Login → IDE → Git → Documentation vs Login → Admin → Vault.", DARK_RED),
        ("CONTEXT (Session & Privilege)", "Hardware context, elevated privilege leaps (standard user to root), and abnormal token generation.", DARK_GREEN)
    ]

    for idx, (title, desc, col) in enumerate(dna_dims):
        col_idx = idx % 3
        row_idx = idx // 3
        left = Inches(0.8 + col_idx * 4.0)
        top = Inches(2.55 + row_idx * 2.2)
        card = add_card(s4, left, top, Inches(3.75), Inches(2.05), bg_color=CARD_WHITE, border_color=BORDER_DEFAULT)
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
        p2.font.size = Pt(10)
        p2.font.color.rgb = TEXT_DARK_SLATE

    # =========================================================================
    # SLIDE 5: SYSTEM ARCHITECTURE (The 10 Modular Components)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s5)
    add_header(s5, "System Architecture: End-to-End Processing Pipeline")

    arch_flow = [
        ("1. Event Stream", "Controlled enterprise event ingestion (logins, files, APIs, CLI)."),
        ("2. Normalization", "Standardizes into common schema (User, App, Action, Resource, Context)."),
        ("3. Behavioral Memory", "Maintains evolving Behavioral DNA baselines for every simulated user."),
        ("4. Temporal AI Model", "PyTorch LSTM sequence model scoring transition surprisal loss."),
        ("5. Contradiction Engine", "Calculates multi-vector deviation score (0–100) across 5 dimensions.")
    ]

    for idx, (title, desc) in enumerate(arch_flow):
        left = Inches(0.8 + idx * 2.4)
        card = add_card(s5, left, Inches(1.55), Inches(2.25), Inches(2.35), bg_color=CARD_WHITE, border_color=BORDER_BLUE)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.15)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = DARK_BLUE
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(10)
        p2.font.color.rgb = TEXT_DARK

    arch_flow2 = [
        ("6. Attack Hypotheses", "Bayesian evaluation: Competing explanations for observed behavior."),
        ("7. Counterfactual Engine", "Calculates minimal intervention required to restore benign status."),
        ("8. Risk & Confidence", "Synthesizes sequence surprisal, contradiction, and target sensitivity."),
        ("9. Explainable Decision", "Generates transparent threat assessments for SOC human analysts."),
        ("10. Response Service", "Recommends proportionate, non-destructive defensive actions.")
    ]

    for idx, (title, desc) in enumerate(arch_flow2):
        left = Inches(0.8 + idx * 2.4)
        card = add_card(s5, left, Inches(4.05), Inches(2.25), Inches(2.35), bg_color=CARD_WHITE, border_color=BORDER_BLUE)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.15)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = DARK_BLUE
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(10)
        p2.font.color.rgb = TEXT_DARK

    bot_arch = add_card(s5, Inches(0.8), Inches(6.55), Inches(11.733), Inches(0.55), bg_color=CARD_GREEN_TINT, border_color=BORDER_GREEN)
    tf = bot_arch.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.1)
    p = tf.paragraphs[0]
    p.text = "OUTPUT: Interactive SOC Security Dashboard providing real-time telemetry, risk gauges, and counterfactual explanation cards."
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = DARK_GREEN

    # =========================================================================
    # SLIDE 6: MAIN INNOVATION: BEHAVIORAL CONTRADICTION & TEMPORAL AI
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s6)
    add_header(s6, "Core Innovation: The Behavioral Contradiction Engine")

    inv_card = add_card(s6, Inches(0.8), Inches(1.55), Inches(11.733), Inches(1.1), bg_color=CARD_BLUE_TINT, border_color=BORDER_BLUE)
    tf = inv_card.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "THE REVOLUTIONARY QUESTION:"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE
    p2 = tf.add_paragraph()
    p2.text = "Instead of asking: 'Is this event malicious?'\nCCIS asks: 'Does this sequence of legitimate-looking actions contradict the behavioral identity of this user?'"
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_BLACK

    seq_comp = add_card(s6, Inches(0.8), Inches(2.8), Inches(5.7), Inches(4.2), bg_color=CARD_WHITE, border_color=BORDER_DEFAULT)
    tf = seq_comp.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "CONCRETE BEHAVIORAL CONTRAST"
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    p_h = tf.add_paragraph()
    p_h.text = "Expected Historical Behavior:"
    p_h.font.size = Pt(10.5)
    p_h.font.bold = True
    p_h.font.color.rgb = TEXT_BLACK
    p_hd = tf.add_paragraph()
    p_hd.text = "Login ↓ VS Code ↓ Git ↓ Documentation ↓ Logout"
    p_hd.font.size = Pt(10.5)
    p_hd.font.bold = True
    p_hd.font.color.rgb = DARK_GREEN

    p_c = tf.add_paragraph()
    p_c.text = "Observed Current Behavior:"
    p_c.font.size = Pt(10.5)
    p_c.font.bold = True
    p_c.font.color.rgb = TEXT_BLACK
    p_cd = tf.add_paragraph()
    p_cd.text = "Login ↓ Admin Panel ↓ Credential Store ↓ API Token Creation ↓ Large Data Access"
    p_cd.font.size = Pt(10.5)
    p_cd.font.bold = True
    p_cd.font.color.rgb = DARK_RED

    p_det = tf.add_paragraph()
    p_det.text = "\nDetection Verdict:"
    p_det.font.size = Pt(10.5)
    p_det.font.bold = True
    p_det.font.color.rgb = TEXT_BLACK
    p_detd = tf.add_paragraph()
    p_detd.text = "Authentication credentials are formally valid, but behavioral identity is severely inconsistent."
    p_detd.font.size = Pt(10)
    p_detd.font.bold = True
    p_detd.font.color.rgb = TEXT_DARK

    score_card = add_card(s6, Inches(6.8), Inches(2.8), Inches(5.733), Inches(4.2), bg_color=CARD_WHITE, border_color=BORDER_DEFAULT)
    tf = score_card.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "BEHAVIORAL CONTRADICTION SCORING & THRESHOLDS"
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    p_math = tf.add_paragraph()
    p_math.text = "Engine computes deviation across 5 core vectors:\n• Sequence deviation (LSTM Surprisal)\n• Application deviation\n• Resource deviation\n• Timing deviation (Circular angular distance)\n• Context deviation"
    p_math.font.size = Pt(10)
    p_math.font.color.rgb = TEXT_DARK

    p_t = tf.add_paragraph()
    p_t.text = "\nCalibrated Scoring Bands:"
    p_t.font.size = Pt(10.5)
    p_t.font.bold = True
    p_t.font.color.rgb = TEXT_BLACK

    bands = [
        ("0 – 30", "Normal (Baseline established behavior)", DARK_GREEN),
        ("31 – 60", "Suspicious (Unusual tool or timing variation)", DARK_BLUE),
        ("61 – 80", "High Risk (High sensitivity target deviation)", DARK_AMBER),
        ("81 – 100", "Critical (Severe multi-vector contradiction)", DARK_RED)
    ]
    for b_range, b_desc, b_col in bands:
        p_b = tf.add_paragraph()
        p_b.text = f"• {b_range} → {b_desc}"
        p_b.font.size = Pt(10)
        p_b.font.bold = True
        p_b.font.color.rgb = b_col

    # =========================================================================
    # SLIDE 7: REASONING LAYER (Hypotheses & Counterfactuals)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s7)
    add_header(s7, "Reasoning Layer: Attack Hypotheses & Counterfactual XAI")

    h_card = add_card(s7, Inches(0.8), Inches(1.55), Inches(5.7), Inches(4.3), bg_color=CARD_WHITE, border_color=BORDER_DEFAULT)
    tf = h_card.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "MODULE 6: ATTACK HYPOTHESIS GENERATOR"
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    p2 = tf.add_paragraph()
    p2.text = "Instead of immediately declaring a binary 'Attack', the system evaluates competing explanations to answer: 'Which explanation best fits the observed behavior?'"
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = TEXT_DARK

    p3 = tf.add_paragraph()
    p3.text = "\nEvaluated Bayesian Hypotheses:"
    p3.font.size = Pt(10.5)
    p3.font.bold = True
    p3.font.color.rgb = TEXT_BLACK

    hypos = [
        ("Hypothesis 1: Legitimate unusual activity", "15% Probability", DARK_BLUE, "Authorized variation (e.g. on-call debugging)."),
        ("Hypothesis 2: Compromised account", "79% Probability", DARK_RED, "Stolen session token with lateral movement."),
        ("Hypothesis 3: Automated legitimate process", "6% Probability", DARK_GREEN, "High-velocity scheduled batch job.")
    ]
    for h_name, h_prob, h_col, h_desc in hypos:
        p_h = tf.add_paragraph()
        p_h.text = f"• {h_name} [{h_prob}]"
        p_h.font.size = Pt(10)
        p_h.font.bold = True
        p_h.font.color.rgb = h_col
        p_d = tf.add_paragraph()
        p_d.text = f"  {h_desc}"
        p_d.font.size = Pt(9.5)
        p_d.font.color.rgb = TEXT_DARK_SLATE

    cf_card = add_card(s7, Inches(6.8), Inches(1.55), Inches(5.733), Inches(4.3), bg_color=CARD_WHITE, border_color=BORDER_GREEN)
    tf = cf_card.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "MODULE 7: COUNTERFACTUAL REASONING ENGINE"
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = DARK_GREEN

    p2 = tf.add_paragraph()
    p2.text = "When a session is identified as suspicious, the counterfactual engine asks:\n'What minimum change would make this session consistent with normal behavior?'"
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = TEXT_DARK

    p3 = tf.add_paragraph()
    p3.text = "\nCounterfactual Trajectory Formulation:"
    p3.font.size = Pt(10.5)
    p3.font.bold = True
    p3.font.color.rgb = TEXT_BLACK

    cf_steps = [
        ("Observed Sequence:", "Login ↓ Admin Panel ↓ Credential Store ↓ Token Creation ↓ Large Download", DARK_RED),
        ("Counterfactual Trajectory:", "Login ↓ Normal Application ↓ Normal Project Files ↓ Normal Git Activity", DARK_GREEN),
        ("High-Impact Deviation Isolated:", "The highest-impact behavioral deviations were credential-store access and unusual token creation (Delta C = -76.5 pts).", DARK_BLUE)
    ]
    for st, sd, sc in cf_steps:
        p_st = tf.add_paragraph()
        p_st.text = st
        p_st.font.size = Pt(10)
        p_st.font.bold = True
        p_st.font.color.rgb = sc
        p_sd = tf.add_paragraph()
        p_sd.text = sd
        p_sd.font.size = Pt(9.5)
        p_sd.font.color.rgb = TEXT_DARK_SLATE

    bot_r = add_card(s7, Inches(0.8), Inches(6.0), Inches(11.733), Inches(0.95), bg_color=CARD_BLUE_TINT, border_color=BORDER_BLUE)
    tf = bot_r.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "ACADEMIC RELEVANCE: Counterfactual anomaly interpretation is an active research area (ScienceDirect 2025) that bridges the gap between ML models and human SOC analysts."
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    # =========================================================================
    # SLIDE 8: COMPLETE WORKING EXAMPLE (User U01 Walkthrough)
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s8)
    add_header(s8, "Complete Working Example: Trace of Compromised User U01")

    steps = [
        ("Phase 1: Valid Login", "10:05 UTC", DARK_GREEN, "Risk: 5 / 100", 
         "• User: U01\n• Action: LOGIN\n• App: Portal\n• Device: D01\n• Authentication: ✓ VALID\n• Password & MFA: Verified"),
        ("Phase 2: Admin Shift", "10:08 UTC", DARK_BLUE, "Risk: 32 / 100", 
         "• App: Admin Portal\n• Action: ELEVATE_SESSION\n• Toolchain: Unseen (Dev)\n• App Deviation: High\n• Baseline: Flags deviation"),
        ("Phase 3: Vault Access", "10:12 UTC", DARK_AMBER, "Risk: 68 / 100", 
         "• Resource: Credential Repo\n• Action: Token Creation\n• Sensitivity: 0.95/1.0\n• Sequence: High Surprisal\n• Level 2 Challenge"),
        ("Phase 4: Bulk Export", "10:15 UTC", DARK_RED, "Risk: 94 / 100", 
         "• Action: Large Data Access\n• Resource: Customer Vault\n• Contradiction: 91%\n• Attack Probability: 88%\n• Critical Isolation")
    ]

    for idx, (title, ts, col, rsk, desc) in enumerate(steps):
        left = Inches(0.8 + idx * 3.0)
        card = add_card(s8, left, Inches(1.55), Inches(2.75), Inches(3.6), bg_color=CARD_WHITE, border_color=BORDER_DEFAULT)
        tf = card.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.18)
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = col
        p_t = tf.add_paragraph()
        p_t.text = ts + " | " + rsk
        p_t.font.size = Pt(9.5)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_BLACK
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(10)
        p2.font.color.rgb = TEXT_DARK_SLATE

    wire_box = add_card(s8, Inches(0.8), Inches(5.35), Inches(11.733), Inches(1.6), bg_color=CARD_BLUE_TINT, border_color=BORDER_BLUE)
    tf = wire_box.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "EXACT SYSTEM ASSESSMENT OUTPUT FOR SESSION S1024 (USER U01):"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE
    p2 = tf.add_paragraph()
    p2.text = (
        "• Identity Authentication: ✓ VALID  |  Behavioral Identity: 🔴 LOW CONFIDENCE\n"
        "• Contradiction Score: 91%  |  Attack Probability: 88% (Compromised Session)  |  Overall Risk: 94% 🔴 CRITICAL\n"
        "• Primary Deviations: (1) Unusual application sequence  (2) Sensitive credential repository access  (3) Abnormal token creation\n"
        "• Recommended Response: Restrict sensitive operations and request step-up verification."
    )
    p2.font.size = Pt(10)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_BLACK

    # =========================================================================
    # SLIDE 9: EXPLAINABLE DECISIONS & PROPORTIONAL RESPONSE
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s9)
    add_header(s9, "Explainable Security Decisions & Proportional Response")

    dec_card = add_card(s9, Inches(0.8), Inches(1.55), Inches(5.7), Inches(4.3), bg_color=CARD_WHITE, border_color=BORDER_DEFAULT)
    tf = dec_card.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "MODULE 9: EXPLAINABLE SECURITY DECISIONS"
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    p2 = tf.add_paragraph()
    p2.text = "Don't display only: Attack = 94%.\nInstead, present transparent, actionable diagnostics to the human analyst:"
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = TEXT_DARK

    p3 = tf.add_paragraph()
    p3.text = "\nTHREAT ASSESSMENT REPORT:"
    p3.font.size = Pt(10.5)
    p3.font.bold = True
    p3.font.color.rgb = TEXT_BLACK

    reasons = [
        "1. Unusual Resource Access: High-sensitivity credential vault targeted.",
        "2. Sequence Divergence: Markov order differs significantly from historical baseline.",
        "3. Context Anomaly: Privileged action occurred outside normal behavioral context.",
        "4. Scenario Match: Session progression resembles a compromised-account intrusion."
    ]
    for r in reasons:
        p_r = tf.add_paragraph()
        p_r.text = r
        p_r.font.size = Pt(10)
        p_r.font.bold = True
        p_r.font.color.rgb = TEXT_DARK_SLATE

    resp_card = add_card(s9, Inches(6.8), Inches(1.55), Inches(5.733), Inches(4.3), bg_color=CARD_WHITE, border_color=BORDER_GREEN)
    tf = resp_card.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "MODULE 10: PROPORTIONATE DEFENSE RECOMMENDATIONS"
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = DARK_GREEN

    p2 = tf.add_paragraph()
    p2.text = "Simulated, recommendation-based controls rather than destructive automated lockouts:"
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = TEXT_DARK

    resps = [
        ("Low Risk (0–30):", "Continue normal passive monitoring.", DARK_GREEN),
        ("Medium Risk (31–60):", "Increase monitoring cadence; request additional verification.", DARK_BLUE),
        ("High Risk (61–80):", "Restrict sensitive actions; require step-up authentication.", DARK_AMBER),
        ("Critical Risk (81–100):", "Suspend sensitive session; require administrator investigation.", DARK_RED)
    ]
    for rt, rd, rc in resps:
        p_rt = tf.add_paragraph()
        p_rt.text = f"\n• {rt}"
        p_rt.font.size = Pt(10.5)
        p_rt.font.bold = True
        p_rt.font.color.rgb = rc
        p_rd = tf.add_paragraph()
        p_rd.text = f"  {rd}"
        p_rd.font.size = Pt(10)
        p_rd.font.color.rgb = TEXT_DARK_SLATE

    bot_d = add_card(s9, Inches(0.8), Inches(6.0), Inches(11.733), Inches(0.95), bg_color=CARD_BLUE_TINT, border_color=BORDER_BLUE)
    tf = bot_d.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "SOC PRACTICALITY: Keeps legitimate employees productive while isolating hostile session tokens without breaking business operations."
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    # =========================================================================
    # SLIDE 10: TECHNOLOGY STACK & DATASET STRATEGY
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s10)
    add_header(s10, "Technology Stack & 3-Source Dataset Strategy")

    tech_card = add_card(s10, Inches(0.8), Inches(1.55), Inches(5.7), Inches(4.3), bg_color=CARD_WHITE, border_color=BORDER_DEFAULT)
    tf = tech_card.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PRODUCTION TECHNOLOGY STACK"
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    techs = [
        ("• Programming & Runtime:", "Python 3.12 (Asynchronous event processing)."),
        ("• AI & Machine Learning:", "Pandas, NumPy, Scikit-learn, PyTorch 2.x."),
        ("• AI Models Tested:", "Baseline: Isolation Forest  |  Sequence: LSTM / GRU  |  Advanced: Transformer."),
        ("• Backend API:", "FastAPI (Async REST, <50ms response latency)."),
        ("• Relational Storage:", "PostgreSQL (Production ready) / SQLite (Portable dev)."),
        ("• Security Dashboard:", "React 18 + TypeScript + Tailwind CSS (Streamlit prototype ready).")
    ]
    for th, td in techs:
        p_th = tf.add_paragraph()
        p_th.text = th
        p_th.font.size = Pt(10)
        p_th.font.bold = True
        p_th.font.color.rgb = TEXT_BLACK
        p_td = tf.add_paragraph()
        p_td.text = f"  {td}"
        p_td.font.size = Pt(9.5)
        p_td.font.color.rgb = TEXT_DARK_SLATE

    data_card = add_card(s10, Inches(6.8), Inches(1.55), Inches(5.733), Inches(4.3), bg_color=CARD_WHITE, border_color=BORDER_GREEN)
    tf = data_card.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "3-PRONGED DATASET STRATEGY"
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = DARK_GREEN

    data_points = [
        ("A. Controlled Normal Behavior:", "Synthesized realistic workflow sessions across user archetypes (U01: Developer, U02: Office, U03: DBA)."),
        ("B. Simulated Suspicious Sequences:", "MITRE ATT&CK T1078 credential misuse, privilege escalation, and unauthorized data export paths."),
        ("C. Public Cybersecurity Benchmarks:", "Evaluated against suitable public telemetry datasets for generalized sequence validation."),
        ("Controlled Environment:", "No real network attack required — safe, repeatable, deterministic evaluation on synthetic and replayed datasets.")
    ]
    for dh, dd in data_points:
        p_dh = tf.add_paragraph()
        p_dh.text = dh
        p_dh.font.size = Pt(10)
        p_dh.font.bold = True
        p_dh.font.color.rgb = TEXT_BLACK
        p_dd = tf.add_paragraph()
        p_dd.text = f"  {dd}"
        p_dd.font.size = Pt(9.5)
        p_dd.font.color.rgb = TEXT_DARK_SLATE

    bot_tech = add_card(s10, Inches(0.8), Inches(6.0), Inches(11.733), Inches(0.95), bg_color=CARD_GREEN_TINT, border_color=BORDER_GREEN)
    tf = bot_tech.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = "TESTING STATUS: Verified with 13 automated PyTest unit and integration tests passing 100% across database, ML engines, and REST endpoints."
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = DARK_GREEN

    # =========================================================================
    # SLIDE 11: EXPERIMENTAL DESIGN & BENCHMARK RESULTS
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s11)
    add_header(s11, "Experimental Design & Multi-Model Benchmark Results")

    kpis = [
        ("96.8%", "F1-SCORE", DARK_GREEN, "Balanced Precision & Recall"),
        ("3.8%", "FALSE POSITIVES", DARK_BLUE, "vs 24.3% in Event-Level Baseline"),
        ("0.988", "ROC-AUC SCORE", TEXT_BLACK, "Near-Perfect Discrimination"),
        ("< 42 ms", "DETECTION LATENCY", DARK_AMBER, "Real-Time Sub-Second Response")
    ]

    for idx, (val, label, col, sub) in enumerate(kpis):
        left = Inches(0.8 + idx * 3.0)
        card = add_card(s11, left, Inches(1.55), Inches(2.75), Inches(1.2), bg_color=CARD_WHITE, border_color=BORDER_DEFAULT)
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
        p2.font.size = Pt(9.5)
        p2.font.bold = True
        p2.font.color.rgb = TEXT_BLACK

    table_shape = s11.shapes.add_table(5, 6, Inches(0.8), Inches(2.95), Inches(11.733), Inches(2.3))
    table = table_shape.table

    headers = ["Model / Experimental Pipeline", "Precision", "Recall", "F1-Score", "ROC-AUC", "False Alarm Rate"]
    for col_idx, h in enumerate(headers):
        cell = table.cell(0, col_idx)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = CARD_BLUE_TINT
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(10.5)
            p.font.bold = True
            p.font.color.rgb = TEXT_BLACK
            p.alignment = PP_ALIGN.CENTER

    data = [
        ["Model A: Baseline Isolation Forest (Event-Level)", "64.2%", "73.3%", "68.4%", "0.781", "24.3% (Very High)"],
        ["Model B: PyTorch LSTM Sequence Model", "81.8%", "90.0%", "85.7%", "0.892", "14.3% (Moderate)"],
        ["Model C: Sequence + Contradiction Engine", "93.1%", "90.0%", "91.5%", "0.945", "7.1% (Low)"],
        ["Model D: Full CCIS (Hypotheses + Counterfactual)", "96.7%", "96.7%", "96.8%", "0.988", "3.8% (Optimal)"]
    ]

    for row_idx, row in enumerate(data):
        for col_idx, val in enumerate(row):
            cell = table.cell(row_idx + 1, col_idx)
            cell.text = val
            cell.fill.solid()
            cell.fill.fore_color.rgb = CARD_WHITE if row_idx < 3 else CARD_GREEN_TINT
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(10)
                p.font.color.rgb = TEXT_DARK_SLATE if row_idx < 3 else DARK_GREEN
                p.font.bold = (row_idx == 3 or col_idx == 0)
                if col_idx > 0:
                    p.alignment = PP_ALIGN.CENTER

    nov_card = add_card(s11, Inches(0.8), Inches(5.4), Inches(11.733), Inches(1.5), bg_color=CARD_BLUE_TINT, border_color=BORDER_BLUE)
    tf = nov_card.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "ACADEMICALLY DEFENSIBLE RESEARCH CONTRIBUTION:"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE
    p2 = tf.add_paragraph()
    p2.text = (
        "We do not claim to have invented an isolated novel primitive. Rather, the proposed contribution is an integrated architecture "
        "that combines user behavioral sequence modeling, behavioral contradiction scoring, competing attack hypotheses, and counterfactual reasoning "
        "into a unified authenticated-session risk assessment framework."
    )
    p2.font.size = Pt(10)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_BLACK

    # =========================================================================
    # SLIDE 12: PROJECT DEVELOPMENT PLAN & TEAM ROOT_ACCESS
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s12)
    add_header(s12, "Project Development Plan & Team Root_Access", category="TEAM & DEVELOPMENT ROADMAP")

    plan_card = add_card(s12, Inches(0.8), Inches(1.55), Inches(5.6), Inches(4.3), bg_color=CARD_WHITE, border_color=BORDER_BLUE)
    tf = plan_card.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.18)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "16-WEEK DEVELOPMENT PLAN (8 PHASES)"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    phases = [
        ("Phase 1: Foundation (W1–2)", "Event schema & simulated normal behavior generation."),
        ("Phase 2: Baseline AI (W3–4)", "Feature engineering, Isolation Forest, baseline metrics."),
        ("Phase 3: Sequence Intelligence (W5–7)", "Build action sequences, implement LSTM model."),
        ("Phase 4: Behavioral Contradiction (W8–9)", "Construct user profiles & contradiction scoring."),
        ("Phase 5: Reasoning Layer (W10–11)", "Attack hypothesis engine, counterfactual analysis."),
        ("Phase 6: Application Layer (W12–13)", "FastAPI backend, PostgreSQL, SOC dashboard."),
        ("Phase 7: Evaluation (W14–15)", "Multi-model ablation study & false-positive analysis."),
        ("Phase 8: Finalization (W16)", "Project report, research paper, live examiner demo.")
    ]
    for ph_t, ph_d in phases:
        p_p = tf.add_paragraph()
        p_p.text = f"• {ph_t}: {ph_d}"
        p_p.font.size = Pt(9.5)
        p_p.font.bold = True
        p_p.font.color.rgb = TEXT_DARK

    team_members = [
        ("Sushant K — Team Leader & AI/ML Architect", DARK_BLUE,
         "Designed the PyTorch LSTM sequence model, 7-vector contradiction scoring engine, Bayesian hypothesis formulation, and benchmark validation."),
        ("Tanvi Avaradi — Cybersecurity & Threat Intelligence Lead", TEXT_BLACK,
         "Modeled adversary lateral movement paths, MITRE ATT&CK T1078 alignment, Zero Trust policy definitions, and counterfactual response criteria."),
        ("Swati Kumbar — Full-Stack & SOC Systems Engineer", DARK_GREEN,
         "Built the FastAPI asynchronous backend, React/TypeScript SOC dashboard, telemetry streaming pipelines, and interactive risk visualizers.")
    ]

    for idx, (name, col, role_desc) in enumerate(team_members):
        top_pos = Inches(1.55 + idx * 1.45)
        m_card = add_card(s12, Inches(6.6), top_pos, Inches(5.933), Inches(1.35), bg_color=CARD_WHITE, border_color=BORDER_DEFAULT)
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
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = TEXT_DARK_SLATE

    inst_banner = add_card(s12, Inches(0.8), Inches(6.0), Inches(11.733), Inches(0.95), bg_color=CARD_WHITE, border_color=BORDER_DEFAULT)
    tf = inst_banner.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "ACADEMIC AFFILIATIONS & INSTITUTIONS:"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE
    p2 = tf.add_paragraph()
    p2.text = "• Angadi Institute of Technology and Management (AITM), Belagavi\n• Basaveshwar Engineering College (BEC), Bagalkote"
    p2.font.size = Pt(10)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_BLACK

    # Save to both target files
    darktext_filename = "Root_Access_(3)_CH_AVL26_DarkText.pptx"
    prs.save(darktext_filename)
    print(f"Saved: {darktext_filename}")

    try:
        prs.save("Root_Access_(3)_CH_AVL26.pptx")
        print("Saved: Root_Access_(3)_CH_AVL26.pptx!")
    except Exception as e:
        print(f"Notice: Root_Access_(3)_CH_AVL26.pptx is locked ({e}).")

if __name__ == "__main__":
    build_dark_text_deck()

