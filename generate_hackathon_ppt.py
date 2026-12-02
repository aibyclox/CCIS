import sys
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Colors
    BG_DARK = RGBColor(11, 15, 25)         # #0B0F19
    CARD_BG = RGBColor(20, 27, 45)         # #141B2D
    CARD_BORDER = RGBColor(38, 50, 79)     # #26324F
    ACCENT_CYAN = RGBColor(14, 165, 233)   # #0EA5E9
    ACCENT_BLUE = RGBColor(56, 189, 248)   # #38BDF8
    ACCENT_GREEN = RGBColor(16, 185, 129)  # #10B981
    ACCENT_RED = RGBColor(244, 63, 94)     # #F43F5E
    ACCENT_AMBER = RGBColor(245, 158, 11)  # #F59E0B
    TEXT_WHITE = RGBColor(248, 250, 252)   # #F8FAFC
    TEXT_MUTED = RGBColor(148, 163, 184)   # #94A3B8
    TEXT_SUBTLE = RGBColor(100, 116, 139)  # #64748B

    def set_slide_background(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_DARK
        bg.line.fill.background()
        return bg

    def add_header(slide, title_text, category_text="CYBER SECURITY | PROBLEM STATEMENT NO. 3"):
        # Header Badge
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.4), Inches(4.5), Inches(0.35))
        badge.fill.solid()
        badge.fill.fore_color.rgb = CARD_BG
        badge.line.color.rgb = ACCENT_CYAN
        badge.line.width = Pt(1)
        tf = badge.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = category_text
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = ACCENT_CYAN
        p.font.name = "Segoe UI"
        p.alignment = PP_ALIGN.CENTER

        # Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.8), Inches(11.7), Inches(0.8))
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(24)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE
        p.font.name = "Segoe UI"

        # Accent Line
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.55), Inches(11.733), Inches(0.03))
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
    # SLIDE 1: COVER SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)

    # Decorative glow card in center
    cover_card = add_card(s1, Inches(0.8), Inches(0.7), Inches(11.733), Inches(6.1), bg_color=CARD_BG, border_color=ACCENT_CYAN)
    
    # Top Hackathon Tag
    tag_box = s1.shapes.add_textbox(Inches(1.2), Inches(1.0), Inches(11.0), Inches(0.5))
    tf = tag_box.text_frame
    p = tf.paragraphs[0]
    p.text = "SMART INDIA HACKATHON (SIH) | CH_AVL26 | THEME: CYBER SECURITY"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p.font.name = "Segoe UI"

    # Main Title
    title_box = s1.shapes.add_textbox(Inches(1.2), Inches(1.5), Inches(11.0), Inches(1.6))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "CyberShield AI"
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE
    p.font.name = "Segoe UI"
    
    p2 = tf.add_paragraph()
    p2.text = "Agentic AI-Based Predictive Cyber Threat Intelligence & Autonomous Incident Response"
    p2.font.size = Pt(20)
    p2.font.bold = True
    p2.font.color.rgb = ACCENT_BLUE
    p2.font.name = "Segoe UI"

    # Subtitle / Project Name
    sub_box = s1.shapes.add_textbox(Inches(1.2), Inches(3.2), Inches(10.8), Inches(1.0))
    tf = sub_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Project: Cognitive Cyber Immune System (CCIS)"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    p.font.name = "Segoe UI"

    p2 = tf.add_paragraph()
    p2.text = "Autonomous Defense against Valid-Account Credential Abuse via 7-Vector Behavioral Contradiction & Counterfactual Reasoning"
    p2.font.size = Pt(13)
    p2.font.color.rgb = TEXT_MUTED
    p2.font.name = "Segoe UI"

    # Info Grid (3 Cards on bottom)
    card1 = add_card(s1, Inches(1.2), Inches(4.5), Inches(3.4), Inches(1.9))
    tf = card1.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PROBLEM STATEMENT"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "ID: 3\nTitle: CyberShield AI - Agentic AI Threat Intelligence\nCategory: Software / Cyber Security"
    p2.font.size = Pt(11)
    p2.font.color.rgb = TEXT_WHITE

    card2 = add_card(s1, Inches(4.8), Inches(4.5), Inches(3.6), Inches(1.9))
    tf = card2.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "TEAM DETAILS"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = (
        "Team Name: Root_Access\n"
        "Leader: Sushant K\n"
        "Members: Tanvi Avaradi, Swati Kumbar\n"
        "Institutes: Angadi Inst. of Tech. & Mgmt. / Basaveshwar Eng. College"
    )
    p2.font.size = Pt(10)
    p2.font.color.rgb = TEXT_WHITE

    card3 = add_card(s1, Inches(8.6), Inches(4.5), Inches(3.5), Inches(1.9))
    tf = card3.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "LIVE DEPLOYMENT & CODE"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Live Demo URL:\nhttps://cognitive-cyber-immune-system.vercel.app/\n\nStatus: Production Deployed (Vercel + FastAPI)\nAPI Documentation: /docs"
    p2.font.size = Pt(11)
    p2.font.color.rgb = ACCENT_GREEN

    # =========================================================================
    # SLIDE 2: PROPOSED SOLUTION & EXECUTIVE SUMMARY
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_header(s2, "Executive Summary: The Cognitive Cyber Immune System (CCIS)")

    # Left Highlight Box
    quote_card = add_card(s2, Inches(0.8), Inches(1.8), Inches(11.733), Inches(1.2), bg_color=CARD_BG, border_color=ACCENT_CYAN)
    tf = quote_card.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "THE PARADIGM SHIFT: BEYOND STATIC PERIMETER DEFENSE"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "\"The credentials are formally valid, but the behavior is inconsistent with the established identity of this user.\"\nCyberShield AI mirrors the human immune system: distinguishing 'Self' from 'Non-Self' dynamically through continuous behavioral contradiction."
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_WHITE

    # 4 Pillar Cards
    pillars = [
        ("🧬 Behavioral DNA Profiling", "Learns individualized baseline habits across 7 dimensions (typical apps, sensitive targets, working hours, and Markovian command sequences).", ACCENT_BLUE),
        ("🧠 PyTorch Neural Sequence", "LSTM sequence model scores surprisal loss over transition workflows in real time, detecting lateral movement within seconds.", ACCENT_CYAN),
        ("⚡ Counterfactual Reasoning", "Answers: 'What minimal intervention would make this session safe?' Isolating root-cause events (Delta C = -76.5 pts) with zero ambiguity.", ACCENT_AMBER),
        ("🛡️ Autonomous Response", "Graduated, proportionate self-healing: Step-up MFA challenges, session throttling, and token quarantine without destructive account lockouts.", ACCENT_GREEN)
    ]

    for idx, (title, desc, color) in enumerate(pillars):
        left = Inches(0.8 + idx * 3.0)
        card = add_card(s2, left, Inches(3.3), Inches(2.75), Inches(3.5))
        tf = card.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = color
        
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(12)
        p2.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 3: PROBLEM STATEMENT & CURRENT SOC CHALLENGES
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_header(s3, "Problem Description: Why Modern SOCs & SIEMs Fail")

    # 4 Problem Cards
    problems = [
        ("1. Valid-Account Credential Abuse", 
         "Infostealers, session cookie hijacking, and AiTM phishing bypass MFA entirely.\n• Credentials are 100% formally valid.\n• Perimeter firewalls & IAM blindly trust authenticated sessions.", 
         ACCENT_RED),
        ("2. Crippling Alert Fatigue & False Positives", 
         "Standard UEBA and threshold rules trigger alerts on every off-hours login or remote travel.\n• 45%+ false positive rates in enterprise SOCs.\n• Real attacks hide beneath thousands of noisy logs.", 
         ACCENT_AMBER),
        ("3. High MTTD & MTTR (Hours to Days)", 
         "Adversaries achieve lateral movement & exfiltration in under 18 minutes.\n• Human analysts take 4+ hours to triage a single incident.\n• Traditional SOAR playbooks are rigid, static, and reactive.", 
         ACCENT_RED),
        ("4. Destructive Blind Response Playbooks", 
         "Traditional responses lock user accounts permanently, freezing critical business operations.\n• Disrupts legitimate executives & on-call engineers.\n• Lack of proportionate, graduated containment.", 
         ACCENT_AMBER)
    ]

    for idx, (title, desc, col) in enumerate(problems):
        col_idx = idx % 2
        row_idx = idx // 2
        left = Inches(0.8 + col_idx * 5.95)
        top = Inches(1.8 + row_idx * 2.6)
        card = add_card(s3, left, top, Inches(5.75), Inches(2.4), border_color=col)
        tf = card.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(12)
        p2.font.color.rgb = TEXT_WHITE

    # =========================================================================
    # SLIDE 4: INNOVATION & UNIQUENESS (THE BIO-IMMUNE PARADIGM)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_header(s4, "Innovation & Uniqueness: Bio-Inspired Cognitive Architecture")

    # Left Container: The Biological Analogy
    bio_card = add_card(s4, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.0), border_color=ACCENT_GREEN)
    tf = bio_card.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "BIOLOGICAL IMMUNE ANALOGY: SELF VS. NON-SELF"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    
    bio_text = (
        "\n• Innate Immunity (Static Firewalls):\n  Blocked foreign invaders at the boundary. Obsolete once pathogens present valid host antigens (stolen MFA tokens).\n\n"
        "• Adaptive Cognitive Immunity (CyberShield AI):\n  Continuously interrogates cellular activity inside the tissue.\n\n"
        "• Digital Antibodies (Dynamic Behavioral DNA):\n  Maintains evolving profiles of typical user actions, tools, and sequence pathways.\n\n"
        "• Proportional Auto-Immune Control:\n  Suppresses benign mutations (legitimate unusual tasks) while neutralizing hostile cell takeovers without killing host organs."
    )
    p2 = tf.add_paragraph()
    p2.text = bio_text
    p2.font.size = Pt(12)
    p2.font.color.rgb = TEXT_WHITE

    # Right Container: 3 Core Breakthroughs
    innovations = [
        ("1. 7-Vector Behavioral Contradiction Engine", 
         "Calculates composite divergence C(E, P_u) across application, resource sensitivity, action, Markovian sequence, working hours, privilege leap, and origin context.", ACCENT_CYAN),
        ("2. Counterfactual Trajectory Reversion (XAI)", 
         "Mathematically isolates: 'What was the exact root cause of the risk spike?' Evaluates counterfactual normal sessions to provide transparent, explainable SOC evidence.", ACCENT_BLUE),
        ("3. 4-Way Bayesian Competing Hypotheses", 
         "Replaces binary true/false triggers with calibrated probabilistic posteriors:\nCompromised Session (~88%) vs. Insider Threat vs. Automated Bot vs. Legitimate Unusual.", ACCENT_AMBER)
    ]

    for idx, (title, desc, col) in enumerate(innovations):
        top = Inches(1.8 + idx * 1.65)
        card = add_card(s4, Inches(6.8), top, Inches(5.733), Inches(1.5), border_color=col)
        tf = card.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(11)
        p2.font.color.rgb = TEXT_WHITE

    # =========================================================================
    # SLIDE 5: AGENTIC AI ARCHITECTURE & WORKFLOW
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_header(s5, "Agentic AI Multi-Agent Architecture & Pipeline Workflow")

    # Multi-Agent Workflow Grid (5 Agents)
    agents = [
        ("Agent 1: Ingestion & Normalizer", "Perception Layer", 
         "• Captures live telemetry events (login, CLI, vaults, SaaS)\n• Extracts device fingerprints, network origins & time tokens\n• Normalizes schema for real-time inference", ACCENT_BLUE),
        ("Agent 2: Behavioral DNA Profiler", "Memory Layer", 
         "• Maintains evolving user baselines\n• Tracks canonical Markov workflow patterns\n• Computes circular work-hour boundaries", ACCENT_CYAN),
        ("Agent 3: Neural Sequence & Contradiction", "Cognitive Layer", 
         "• PyTorch LSTM scores surprisal cross-entropy loss\n• 7-Vector contradiction scoring engine\n• Real-time risk gauge synthesis (0-100)", ACCENT_AMBER),
        ("Agent 4: Threat Hypothesis & XAI", "Reasoning Layer", 
         "• Bayesian competing hypothesis solver\n• Counterfactual trajectory search (Delta C)\n• Generates explainable diagnostic narrative", ACCENT_RED),
        ("Agent 5: Autonomous Response", "Action Layer", 
         "• Proportional playbook dispatcher\n• Step-up MFA, token revocation, honeypot diversion\n• Closed-loop immune memory update", ACCENT_GREEN)
    ]

    for idx, (title, role, desc, col) in enumerate(agents):
        left = Inches(0.8 + idx * 2.4)
        card = add_card(s5, left, Inches(1.8), Inches(2.25), Inches(5.0), border_color=col)
        tf = card.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = col
        
        p_role = tf.add_paragraph()
        p_role.text = f"[{role}]"
        p_role.font.size = Pt(10)
        p_role.font.bold = True
        p_role.font.color.rgb = TEXT_MUTED

        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(10)
        p2.font.color.rgb = TEXT_WHITE

    # =========================================================================
    # SLIDE 6: MATHEMATICAL FORMULATION & 7-VECTOR CONTRADICTION
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_header(s6, "Technical Methodology: Mathematical Formulation & Scoring")

    # Formula Box at Top
    f_box = add_card(s6, Inches(0.8), Inches(1.8), Inches(11.733), Inches(1.1), border_color=ACCENT_CYAN)
    tf = f_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "COMPOSITE BEHAVIORAL CONTRADICTION FORMULATION: C(E, P_u) = Sum(w_k * D_k)"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Where sum(w_k) = 1.0, evaluated continuously across session events E against learned behavioral baseline profile P_u."
    p2.font.size = Pt(11)
    p2.font.color.rgb = TEXT_MUTED

    # 7 Dimensions Grid (2 columns)
    dims_col1 = [
        ("1. Application Deviation (D_app)", "Measures deviation from user's known toolchains (e.g. developer opening admin panels). Penalizes unseen apps by 95.0.", ACCENT_BLUE),
        ("2. Resource Target Deviation (D_res)", "Weighted by intrinsic target sensitivity score: D_res = [45.0 + 55.0 * sigma(res_e)]. High penalty for credential vaults & PII.", ACCENT_RED),
        ("3. Action Deviation (D_act)", "Flags uncharacteristic operations like mass data exports, IAM provisioning, or secret key generation (90.0 penalty).", ACCENT_AMBER),
        ("4. Temporal Sequence Surprise (D_seq)", "Cross-entropy loss over PyTorch LSTM transitions: L_seq = -1/N * Sum(log P(e_{t+1}|e_1...e_t)). Surprisal clipped to [0,100].", ACCENT_CYAN)
    ]

    dims_col2 = [
        ("5. Working Hours Deviation (D_temp)", "Angular circular distance from habitual working hours: D_temp = clip(Delta_circ(t_e, [H_start, H_end]) / 6.0 * 100, 0, 100).", ACCENT_AMBER),
        ("6. Privilege Leap Deviation (D_priv)", "Discrete step function: 0.0 (allowed), 55.0 (leap +1), 98.0 (leap >= +2, e.g. standard user to root/admin).", ACCENT_RED),
        ("7. Context & Origin Deviation (D_ctx)", "D_ctx = 0.4 * DeviceMismatch + 0.6 * AnonymousProxy/TorScore. Identifies geographic impossibilities.", ACCENT_BLUE),
        ("Hypothesis Softmax: P(H_i | E)", "Calibrated posterior over 4 competing hypotheses: P(H_i|E) = exp(S(H_i|E)) / Sum(exp(S(H_j|E))).", ACCENT_GREEN)
    ]

    for idx, (title, desc, col) in enumerate(dims_col1):
        top = Inches(3.1 + idx * 0.98)
        card = add_card(s6, Inches(0.8), top, Inches(5.7), Inches(0.9), border_color=col)
        tf = card.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = TEXT_WHITE

    for idx, (title, desc, col) in enumerate(dims_col2):
        top = Inches(3.1 + idx * 0.98)
        card = add_card(s6, Inches(6.8), top, Inches(5.733), Inches(0.9), border_color=col)
        tf = card.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = TEXT_WHITE

    # =========================================================================
    # SLIDE 7: AUTONOMOUS INCIDENT RESPONSE & GRADUATED PLAYBOOKS
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_header(s7, "Autonomous Incident Response: Proportional Playbooks in Action")

    # 4 Response Levels Cards (Horizontal Layout)
    levels = [
        ("LEVEL 1: LOW RISK\n(Score: 0 - 25)", ACCENT_GREEN, 
         "CONTINUOUS SURVEILLANCE\n\n• Silent event enrichment\n• Dynamic baseline profile learning\n• Zero user friction\n• Business operations uninterrupted"),
        ("LEVEL 2: ELEVATED\n(Score: 26 - 54)", ACCENT_BLUE, 
         "CONTEXTUAL VERIFICATION\n\n• In-band Step-Up MFA Challenge\n• Device re-attestation\n• Honeypot canary token planting\n• Session API rate-limiting"),
        ("LEVEL 3: HIGH RISK\n(Score: 55 - 79)", ACCENT_AMBER, 
         "PROPORTIONATE CONTAINMENT\n\n• Revoke active session tokens\n• Roll back elevated privileges\n• Divert traffic to deceptive sandbox\n• High-priority SOC analyst alert"),
        ("LEVEL 4: CRITICAL\n(Score: 80 - 100)", ACCENT_RED, 
         "AUTONOMOUS IMMUNE NEUTRALIZATION\n\n• Instantaneous credential isolation\n• Network micro-segmentation\n• Counterfactual evidence dispatch\n• Digital antibody creation across fleet")
    ]

    for idx, (title, col, desc) in enumerate(levels):
        left = Inches(0.8 + idx * 3.0)
        card = add_card(s7, left, Inches(1.8), Inches(2.75), Inches(3.6), border_color=col)
        tf = card.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_WHITE

    # Bottom Comparison: CyberShield vs Traditional SOAR
    comp_box = add_card(s7, Inches(0.8), Inches(5.6), Inches(11.733), Inches(1.3), border_color=ACCENT_CYAN)
    tf = comp_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "KEY ADVANTAGE: NON-DESTRUCTIVE DEFENSE POSTURE"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Traditional SOAR triggers destructive account lockouts that freeze critical IT operations and trigger false-alarm outages.\nCyberShield CCIS executes precision surgery: containing compromised credentials and session cookies while preserving business continuity for valid workflows."
    p2.font.size = Pt(11)
    p2.font.color.rgb = TEXT_WHITE

    # =========================================================================
    # SLIDE 8: EXPERIMENTAL VALIDATION & BENCHMARK RESULTS
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_header(s8, "Experimental Validation & Model Evaluation Benchmarks")

    # Metrics Summary Cards at Top
    kpis = [
        ("96.8%", "F1-SCORE", ACCENT_GREEN, "Model D (Full CCIS)"),
        ("3.8%", "FALSE POSITIVE RATE", ACCENT_CYAN, "vs 24.3% in standard UEBA"),
        ("0.988", "ROC-AUC SCORE", ACCENT_BLUE, "Near-perfect discrimination"),
        ("< 42 ms", "INFERENCE LATENCY", ACCENT_AMBER, "Real-time edge response")
    ]

    for idx, (val, label, col, sub) in enumerate(kpis):
        left = Inches(0.8 + idx * 3.0)
        card = add_card(s8, left, Inches(1.8), Inches(2.75), Inches(1.3), border_color=col)
        tf = card.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = val
        p.font.size = Pt(26)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = label + " | " + sub
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = TEXT_WHITE

    # Benchmark Ablation Study Table
    table_shape = s8.shapes.add_table(5, 6, Inches(0.8), Inches(3.3), Inches(11.733), Inches(2.2))
    table = table_shape.table

    headers = ["Model Architecture / Pipeline", "Precision", "Recall", "F1-Score", "ROC-AUC", "False Positive Rate"]
    for col_idx, h in enumerate(headers):
        cell = table.cell(0, col_idx)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(28, 38, 64)
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(11)
            p.font.bold = True
            p.font.color.rgb = ACCENT_CYAN
            p.alignment = PP_ALIGN.CENTER

    data = [
        ["Model A: Baseline Isolation Forest", "64.2%", "73.3%", "68.4%", "0.781", "24.3% (Very High)"],
        ["Model B: PyTorch LSTM Sequence Model", "81.8%", "90.0%", "85.7%", "0.892", "14.3% (Moderate)"],
        ["Model C: Sequence + 7-Vector Contradiction", "93.1%", "90.0%", "91.5%", "0.945", "7.1% (Low)"],
        ["Model D: Full CyberShield CCIS (Hypothesis + XAI)", "96.7%", "96.7%", "96.8%", "0.988", "3.8% (Optimal)"]
    ]

    for row_idx, row in enumerate(data):
        for col_idx, val in enumerate(row):
            cell = table.cell(row_idx + 1, col_idx)
            cell.text = val
            cell.fill.solid()
            cell.fill.fore_color.rgb = CARD_BG if row_idx < 3 else RGBColor(16, 40, 35)
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(10.5)
                p.font.color.rgb = TEXT_WHITE if row_idx < 3 else ACCENT_GREEN
                p.font.bold = (row_idx == 3)
                if col_idx > 0:
                    p.alignment = PP_ALIGN.CENTER

    # Key Finding Box
    finding_box = add_card(s8, Inches(0.8), Inches(5.7), Inches(11.733), Inches(1.2), border_color=ACCENT_GREEN)
    tf = finding_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "RESEARCH FINDING (ABLATION STUDY):"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    p2 = tf.add_paragraph()
    p2.text = "Standalone anomaly detection (Isolation Forest) triggers excessive false positives (24.3%) when users perform legitimate unusual tasks.\nCombining PyTorch LSTM sequence surprisal with the 7-vector contradiction engine and counterfactual reasoning reduces false positive rate to 3.8% while elevating F1-Score to 96.8%."
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = TEXT_WHITE

    # =========================================================================
    # SLIDE 9: TECHNICAL STACK & ARCHITECTURAL FEASIBILITY
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9)
    add_header(s9, "Technical Feasibility: Production Architecture & Stack")

    # 4 Tech Stack Columns
    stack_cols = [
        ("AI / ML Core", ACCENT_BLUE, 
         "• PyTorch 2.x\n  LSTM recurrent temporal sequence modeling\n• Scikit-Learn\n  Isolation Forest statistical baseline\n• NumPy & Pandas\n  Vectorized feature transformation\n• Joblib / PyTorch Weights\n  Serialized model persistence"),
        ("Backend Services", ACCENT_CYAN, 
         "• FastAPI (Python 3.12)\n  Asynchronous high-throughput REST APIs\n• Uvicorn & Pydantic v2\n  Strict typing & validation\n• SQLAlchemy ORM\n  Session state & telemetry models\n• SQLite / PostgreSQL\n  Enterprise relational storage"),
        ("Frontend & SOC UI", ACCENT_AMBER, 
         "• React 18 & TypeScript\n  Type-safe dynamic dashboard\n• Tailwind CSS\n  Cyber dark-mode command center\n• Recharts & Lucide Icons\n  Live risk gauges & telemetry stream\n• Vite Build Tooling\n  Lightning-fast client HMR"),
        ("Cloud & Deployment", ACCENT_GREEN, 
         "• Vercel Edge Network\n  Production web application hosting\n• Docker & Docker Compose\n  Containerized microservices\n• PyTest Suite\n  13 automated integration & unit tests\n• OpenTelemetry Ready\n  Plug-and-play SIEM connector")
    ]

    for idx, (title, col, desc) in enumerate(stack_cols):
        left = Inches(0.8 + idx * 3.0)
        card = add_card(s9, left, Inches(1.8), Inches(2.75), Inches(3.6), border_color=col)
        tf = card.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(11)
        p2.font.color.rgb = TEXT_WHITE

    # Deployment Card at bottom
    dep_card = add_card(s9, Inches(0.8), Inches(5.6), Inches(11.733), Inches(1.3), border_color=ACCENT_CYAN)
    tf = dep_card.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PROVEN FEASIBILITY: FULLY WORKING LIVE DEMONSTRATION"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Production URL: https://cognitive-cyber-immune-system.vercel.app/\nEvaluators can run interactive live attacks (Normal Session vs. Compromised Session vs. Legitimate Unusual) and observe real-time risk scoring, Bayesian hypotheses, and counterfactual trajectory analysis in under 5 minutes."
    p2.font.size = Pt(11)
    p2.font.color.rgb = TEXT_WHITE

    # =========================================================================
    # SLIDE 10: REAL-WORLD IMPACT & INDUSTRY RELEVANCE
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10)
    add_header(s10, "Practicality & Real-World Impact: Enterprise Value Proposition")

    # 3 Large Impact Columns
    impacts = [
        ("1. Dramatic MTTD / MTTR Compression", ACCENT_CYAN,
         "• MTTD reduced from 207 days (Ponemon average) to < 2 seconds.\n"
         "• MTTR reduced from 4.2 hours of manual triage to sub-second autonomous containment.\n"
         "• Intercepts adversary lateral movement before data exfiltration occurs."),
        ("2. SOC Operational ROI & Alert Relief", ACCENT_GREEN,
         "• Filters out 96.2% of false-positive alarms using counterfactual reasoning.\n"
         "• Saves Tier-1 SOC teams 78% in wasted manual investigation hours.\n"
         "• Mitigates analyst burnout and high turnover in cyber defense teams."),
        ("3. Critical Infrastructure Protection", ACCENT_AMBER,
         "• BFSI & FinTech: Prevents unauthorized wire transfers via stolen executive tokens.\n"
         "• Healthcare: Protects patient PII and EHR vaults against ransomware staging.\n"
         "• Government & Defense: Safeguards classified command chains against AiTM breaches.")
    ]

    for idx, (title, col, desc) in enumerate(impacts):
        left = Inches(0.8 + idx * 4.0)
        card = add_card(s10, left, Inches(1.8), Inches(3.75), Inches(3.5), border_color=col)
        tf = card.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(11.5)
        p2.font.color.rgb = TEXT_WHITE

    # Regulatory & Compliance Card
    reg_card = add_card(s10, Inches(0.8), Inches(5.5), Inches(11.733), Inches(1.4), border_color=ACCENT_BLUE)
    tf = reg_card.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "COMPLIANCE & GOVERNANCE READINESS"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_BLUE
    p2 = tf.add_paragraph()
    p2.text = "• SOC 2 Type II & ISO 27001: Provides cryptographically verifiable audit trails of behavioral contradictions.\n• GDPR & DPDP Act: Preserves user privacy via aggregate mathematical sequence abstractions (no invasive keystroke logging).\n• NIST Zero Trust Architecture (SP 800-207): Fulfills the continuous risk-adaptive assessment pillar."
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = TEXT_WHITE

    # =========================================================================
    # SLIDE 11: COMPETITIVE ADVANTAGE & JUDGING CRITERIA
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_background(s11)
    add_header(s11, "Competitive Advantage & Evaluation Criteria Alignment")

    # Evaluation Criteria Alignment (4 boxes matching judging criteria)
    criteria = [
        ("Originality (25%)", ACCENT_CYAN,
         "First-in-class application of bio-inspired adaptive immunity to valid-account cyber attacks. Replaces binary perimeter checks with continuous 7-vector behavioral DNA."),
        ("Feasibility & Practicality (25%)", ACCENT_GREEN,
         "Fully functioning, tested, and production-deployed prototype (Vercel + FastAPI). Sub-42ms latency, containerized with Docker, verified by 13 PyTest suites."),
        ("Innovation (25%)", ACCENT_BLUE,
         "PyTorch LSTM surprisal loss + Counterfactual Trajectory Reversion (Delta C) + 4-way Bayesian competing hypotheses for explainable threat attribution."),
        ("Creativity (25%)", ACCENT_AMBER,
         "Graduated proportional defense matrix (preventing destructive lockout outages) + Digital antibodies for distributed immune memory across enterprise fleets.")
    ]

    for idx, (title, col, desc) in enumerate(criteria):
        col_idx = idx % 2
        row_idx = idx // 2
        left = Inches(0.8 + col_idx * 5.95)
        top = Inches(1.8 + row_idx * 1.7)
        card = add_card(s11, left, top, Inches(5.75), Inches(1.55), border_color=col)
        tf = card.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = col
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(11)
        p2.font.color.rgb = TEXT_WHITE

    # Competitive Table at Bottom
    comp_card = add_card(s11, Inches(0.8), Inches(5.4), Inches(11.733), Inches(1.5), border_color=CARD_BORDER)
    tf = comp_card.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "COMPETITIVE COMPARISON AT A GLANCE"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "• Legacy SIEM (Splunk, QRadar): Static rule matching; blind to valid credentials; high false positive rate (28%+).\n• Modern SOAR (Cortex XSOAR): Hardcoded playbooks; destructive account lockouts; lacks counterfactual reasoning.\n• Pure LLM Chatbots: Slow inference (3-8 seconds); hallucinations; cannot compute mathematical surprisal loss.\n• CyberShield AI (CCIS): Sub-42ms latency; 96.8% F1-score; 3.8% FPR; autonomous non-destructive containment."
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = TEXT_WHITE

    # =========================================================================
    # SLIDE 12: FUTURE ROADMAP & TEAM DETAILS
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_background(s12)
    add_header(s12, "Future Roadmap & Project Team Structure")

    # Roadmap on Left (3 Phases)
    r_card = add_card(s12, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.0), border_color=ACCENT_CYAN)
    tf = r_card.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "FUTURE DEVELOPMENT ROADMAP"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    roadmap_text = (
        "\n• Phase 1: MVP & Core Innovation (Current Milestone)\n"
        "  ✓ 7-Vector contradiction engine & PyTorch LSTM sequence model\n"
        "  ✓ Counterfactual trajectory analysis & Bayesian hypothesis solver\n"
        "  ✓ Live React/FastAPI SOC dashboard deployed on Vercel\n\n"
        "• Phase 2: Enterprise Telemetry Expansion (Months 3 - 6)\n"
        "  - eBPF Linux kernel event collectors & Windows Sysmon / WEF agents\n"
        "  - Direct integrations with Okta, Microsoft Entra ID, and AWS CloudTrail\n"
        "  - Automated MITRE ATT&CK technique mapping & graph visualizer\n\n"
        "• Phase 3: Distributed Fleet Immunity (Months 6 - 12)\n"
        "  - Federated learning across distributed enterprise tenants\n"
        "  - Autonomous deceptive honeynet with canary token injection\n"
        "  - Cross-organization collective immune sharing (ISAC integration)"
    )
    p2 = tf.add_paragraph()
    p2.text = roadmap_text
    p2.font.size = Pt(11)
    p2.font.color.rgb = TEXT_WHITE

    # Team Grid on Right
    t_card = add_card(s12, Inches(6.8), Inches(1.8), Inches(5.733), Inches(5.0), border_color=ACCENT_BLUE)
    tf = t_card.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "TEAM ROOT_ACCESS (SIH AVL26)"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_BLUE

    team_members = (
        "\n• Sushant K — Team Leader & AI/ML Architect\n"
        "  Role: PyTorch LSTM sequence model design, 7-vector contradiction engine,\n"
        "  Bayesian hypothesis calibration & experimental benchmarks.\n\n"
        "• Tanvi Avaradi — Cybersecurity & Threat Intelligence Lead\n"
        "  Role: Attack trajectory modeling, MITRE ATT&CK alignment,\n"
        "  incident response playbooks & counterfactual formulation.\n\n"
        "• Swati Kumbar — Full-Stack & SOC Systems Engineer\n"
        "  Role: FastAPI backend orchestration, React/TypeScript SOC dashboard,\n"
        "  live telemetry streaming & real-time risk gauge visualization.\n\n"
        "• Academic Institution / Affiliation:\n"
        "  Angadi Institute of Technology and Management (AITM)\n"
        "  Basaveshwar Engineering College (BEC)"
    )
    p2 = tf.add_paragraph()
    p2.text = team_members
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = TEXT_WHITE

    # Output filename strictly adhering to hackathon instructions:
    # Team_Name_(Problem_Statement_Number)_CH_AVL26.ppt/pptx
    official_submission_filename = "Root_Access_(3)_CH_AVL26.pptx"
    
    prs.save(official_submission_filename)
    print(f"Successfully generated official hackathon presentation:\n- {official_submission_filename}")

if __name__ == "__main__":
    create_presentation()

