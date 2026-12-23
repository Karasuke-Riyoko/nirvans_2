"""
════════════════════════════════════════════════════════════════════
 SIH 2026 — NIRVANA | 6-SLIDE PITCH DECK GENERATOR
 Team NIRVANS · PS SIH26101 · MoSPI | DIID · Software Category
 Run:  pip install python-pptx   →   python make_deck.py
 Out:  SIH2026_NIRVANA_Pitch_Deck.pptx  (export to PDF for SIH portal)
════════════════════════════════════════════════════════════════════
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# ── PALETTE (Dark Gov-Tech Theme) ──────────────────────────────────
DARK, SURFACE, SURF2, LINE = "0F172A", "1E293B", "263349", "334155"
BLUE, CYAN, GREEN, AMBER   = "4F8CFF", "22D3EE", "34D399", "FBBF24"
WHITE, BODY, MUTED         = "F1F5F9", "C9D6E8", "93A6BF"
F = "Segoe UI"
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]

def C(h): return RGBColor.from_string(h)
def _flat(sh):
    try: sh.shadow.inherit = False
    except Exception: pass

def new_slide():
    s = prs.slides.add_slide(BLANK)
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    r.fill.solid(); r.fill.fore_color.rgb = C(DARK); r.line.fill.background(); _flat(r)
    return s

def rect(s, x, y, w, h, fill, line=None, lw=1.0):
    sh = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = C(fill)
    if line: sh.line.color.rgb = C(line); sh.line.width = Pt(lw)
    else: sh.line.fill.background()
    _flat(sh); return sh

def card(s, x, y, w, h, fill=SURFACE, line=LINE, rad=0.055, lw=1.0):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    try: sh.adjustments[0] = rad
    except Exception: pass
    sh.fill.solid(); sh.fill.fore_color.rgb = C(fill)
    if line: sh.line.color.rgb = C(line); sh.line.width = Pt(lw)
    else: sh.line.fill.background()
    _flat(sh); return sh

def R(t, sz=11, col=WHITE, b=False, i=False):
    return (t, {"size": sz, "color": col, "bold": b, "italic": i})

def P(runs, align=PP_ALIGN.LEFT, after=0, before=0, line=1.0):
    return {"runs": runs, "align": align, "after": after, "before": before, "line": line}

def tbox(s, x, y, w, h, paras, anchor=MSO_ANCHOR.TOP):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for k, para in enumerate(paras):
        p = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
        p.alignment = para["align"]; p.line_spacing = para["line"]
        p.space_before = Pt(para["before"]); p.space_after = Pt(para["after"])
        for txt, st in para["runs"]:
            r = p.add_run(); r.text = txt; f = r.font
            f.size = Pt(st["size"]); f.bold = st["bold"]; f.italic = st["italic"]
            f.color.rgb = C(st["color"]); f.name = F
    return tb

def shape_text(sh, text, sz, col, bold=True):
    tf = sh.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.06)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = text; f = r.font
    f.size = Pt(sz); f.bold = bold; f.color.rgb = C(col); f.name = F

def pill(s, x, y, w, h, fill, text, col, sz=10, line=None):
    sh = card(s, x, y, w, h, fill, line, rad=0.5)
    shape_text(sh, text, sz, col); return sh

def bullets(s, x, y, w, h, items, accent, sz=9.5, lead=WHITE, body=BODY, gap=6, line=1.06):
    paras = []
    for ld, bd in items:
        paras.append(P([R("▸ ", sz, accent, True), R(ld + "  ", sz, lead, True),
                        R(bd, sz, body)], after=gap, line=line))
    return tbox(s, x, y, w, h, paras)

def header(s, title, num, accent=CYAN, sub=None):
    rect(s, 0, 0, 13.333, 0.07, accent)
    pill(s, 0.35, 0.26, 1.72, 0.34, SURF2, "TEAM NIRVANS", CYAN, 9)
    pill(s, 11.9, 0.26, 1.08, 0.34, SURF2, num, AMBER, 9.5, line=AMBER)
    tbox(s, 0.35, 0.64, 11.4, 0.6, [P([R(title, 24, WHITE, True)])])
    rect(s, 0.37, 1.26, 1.35, 0.045, accent)
    rect(s, 1.72, 1.26, 0.85, 0.045, CYAN)
    if sub:
        tbox(s, 0.35, 1.36, 12.63, 0.22, [P([R(sub, 9.5, MUTED, False, True)])])

def footer(s):
    rect(s, 0.35, 7.13, 12.63, 0.012, LINE)
    tbox(s, 0.35, 7.19, 8.6, 0.24,
         [P([R("Smart India Hackathon 2026 · Idea Submission — SIH Template Compliant (6 Slides)", 8.5, MUTED)])])
    tbox(s, 9.0, 7.19, 3.98, 0.24,
         [P([R("TEAM NIRVANS · MoSPI | DIID · SIH26101", 8.5, MUTED)], align=PP_ALIGN.RIGHT)])

def field(s, x, y, w, h, label, value, vcol=WHITE, vsz=13, vbold=True):
    card(s, x, y, w, h, SURFACE, LINE)
    rect(s, x + 0.14, y + 0.16, 0.045, h - 0.32, vcol)
    tbox(s, x + 0.32, y + 0.13, w - 0.5, 0.2, [P([R(label, 8.5, MUTED, True)])])
    tbox(s, x + 0.32, y + 0.36, w - 0.5, h - 0.44, [P([R(value, vsz, vcol, vbold)], line=1.0)])

def stat(s, x, y, w, h, val, lab, col):
    card(s, x, y, w, h, SURFACE, col, rad=0.09, lw=1.25)
    tbox(s, x, y + 0.13, w, 0.44, [P([R(val, 23, col, True)], align=PP_ALIGN.CENTER)])
    tbox(s, x, y + 0.63, w, 0.3, [P([R(lab, 8.5, MUTED, True)], align=PP_ALIGN.CENTER)])

def flow(s, x, y, w, steps, accent):
    bh, cy = 0.30, y
    for i, st in enumerate(steps):
        c = card(s, x, cy, w, bh, SURF2, accent, rad=0.16)
        shape_text(c, st, 9, WHITE, True); cy += bh
        if i < len(steps) - 1:
            a = s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE,
                Inches(x + w/2 - 0.07), Inches(cy + 0.005), Inches(0.14), Inches(0.09))
            a.rotation = 180
            a.fill.solid(); a.fill.fore_color.rgb = C(accent); a.line.fill.background(); _flat(a)
            cy += 0.10
    return cy

def notes(s, text): s.notes_slide.notes_text_frame.text = text

# ═══════════════ SLIDE 1 — TITLE PAGE ═══════════════
def slide1():
    s = new_slide()
    rect(s, 0, 0, 8.2, 0.07, BLUE); rect(s, 8.2, 0, 5.133, 0.07, CYAN)
    tbox(s, 0.35, 0.2, 7.0, 0.3, [P([R("SMART INDIA HACKATHON 2026", 12.5, AMBER, True)])])
    tbox(s, 6.4, 0.2, 6.58, 0.3, [P([R("Ministry of Statistics & Programme Implementation (MoSPI) · DIID",
        10, MUTED)], align=PP_ALIGN.RIGHT)])
    tbox(s, 0.35, 0.58, 12.63, 0.8, [P([R("NIRVANA", 46, WHITE, True), R("  ●", 22, CYAN, True)])])
    tbox(s, 0.38, 1.4, 12.6, 0.4, [P([R("AI-Enabled Skill Intelligence & Closed-Loop Adaptive Learning Platform for India's Official Statistical System",
        14.5, CYAN)])])
    # Official SIH template fields
    field(s, 0.35, 2.02, 2.9, 0.92, "PROBLEM STATEMENT ID", "SIH26101", AMBER, 17)
    field(s, 3.37, 2.02, 6.35, 0.92, "THEME",
          "Smart Education · Civil Service Governance · Mission Karmayogi", WHITE, 11)
    field(s, 9.84, 2.02, 3.14, 0.92, "PS CATEGORY", "SOFTWARE", GREEN, 15)
    field(s, 0.35, 3.06, 12.63, 1.0, "PROBLEM STATEMENT TITLE",
          "Smart Civil Service Competency Mapping, Dynamic Skill-Gap Remediation & Predictive Training Intelligence",
          WHITE, 13.5)
    field(s, 0.35, 4.18, 6.24, 0.72, "TEAM ID (REGISTERED ON PORTAL)", "(Registered on SIH Portal)", BODY, 11.5, False)
    field(s, 6.74, 4.18, 6.24, 0.72, "TEAM NAME (REGISTERED ON PORTAL)", "NIRVANS", CYAN, 15)
    # Tagline callout
    tg = card(s, 0.35, 5.08, 12.63, 0.72, SURF2, AMBER, rad=0.12, lw=1.25)
    tbox(s, 0.55, 5.08, 12.23, 0.72,
         [P([R("“ ", 13, AMBER, True),
             R("Transitioning Civil Service Capacity Building from ", 12, WHITE, False, True),
             R("Rules-Based Nominations", 12, AMBER, True, True),
             R(" to ", 12, WHITE, False, True),
             R("Roles-Based Competency", 12, GREEN, True, True),
             R(" under Mission Karmayogi ", 12, WHITE, False, True),
             R("”", 13, AMBER, True)], align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.MIDDLE)
    # Stat badges
    bx = 0.35
    for val, lab, col in [("45", "OFFICIAL COMPETENCIES", BLUE), ("70", "INTEGRATED PROGRAMMES", CYAN),
                          ("6-SIGNAL", "COMPETENCY PROFILER", GREEN), ("100%", "OFFLINE AIR-GAPPED", AMBER)]:
        stat(s, bx, 5.98, 3.03, 1.08, val, lab, col); bx += 3.2
    footer(s)
    notes(s, "Open with the hook: Rules→Roles under Mission Karmayogi. "
             "45 competencies · 70 programmes · 6-signal profiler · 100% air-gapped.")

# ═══════════════ SLIDE 2 — PROPOSED SOLUTION ═══════════════
def slide2():
    s = new_slide()
    header(s, "PROPOSED SOLUTION (Describe your Idea/Solution/Prototype)", "02 / 06", CYAN,
           sub="One closed loop: Profiler → Gaps → Sequenced Learning → AI Assessment → Verified Certification — 100% air-gapped.")
    cards = [
        ("① DETAILED EXPLANATION OF THE PROPOSED SOLUTION", BLUE, [
            ("Domain-Specific AI Ecosystem", "purpose-built for MoSPI · NSO · NSSTA · State DES to operationalize Mission Karmayogi capacity building."),
            ("6-Signal Competency Profiler", "tenure curves + qualifications + assignment NLP + training history + damped self-ratings + test scores → explainable 0–5 rating across 45 competencies."),
            ("Two-Stage Submodular Recommender", "sequenced Foundation → Intermediate → Advanced pathways curated from 70 iGOT Karmayogi + NSSTA programmes."),
            ("Closed-Loop Assessment + Word (.docx) Engine", "ingests official manuals (.docx/.pptx/.pdf/.txt), generates bilingual quizzes, auto-grades, writes verified skills back, exports official MoSPI exam papers — zero dependencies.")]),
        ("② HOW IT ADDRESSES THE PROBLEM", CYAN, [
            ("Kills Training Mismatch", "multi-target gap vectors vs Current Cadre Role + Promotional Ladder + Strategic Division Priorities — no arbitrary seniority nominations."),
            ("Kills “Duplicate Course Syndrome”", "submodular math makes repeated beginner-Python assignments mathematically impossible."),
            ("Guarantees the Sovereign Air-Gap", "runs 100% offline on secure government servers — zero cloud APIs, zero recurring cost."),
            ("Bridges Digital & Physical Exams", "in-browser testing + 1-click formal MoSPI Word (.docx) papers & answer keys for field training centres.")]),
        ("③ INNOVATION AND UNIQUENESS OF THE SOLUTION", GREEN, [
            ("Tenure Absorption Asymmetry", "emerging tech (AI · ML · Cloud) absorbs only ~30% via tenure — honestly surfaces digital gaps in senior cadres."),
            ("Submodular Residual-Gap Optimisation", "addressed gaps decay γ = 0.55 after every pick → maximum competency uplift per learning hour."),
            ("Mid-Similarity Distractor Generation", "options isolated to 0.06 ≤ cosine ≤ 0.88 — no obvious giveaways, no confusing synonyms."),
            ("Zero-Dependency Document Engineering", "pure stdlib zipfile + XML → publication-ready Word (.docx) exam papers with no Microsoft Office.")])]
    x = 0.35
    for title, acc, items in cards:
        card(s, x, 1.66, 4.13, 5.28)
        rect(s, x + 0.14, 1.8, 3.85, 0.05, acc)
        tbox(s, x + 0.22, 1.96, 3.69, 0.62, [P([R(title, 11.5, acc, True)], line=1.02)])
        bullets(s, x + 0.22, 2.68, 3.69, 4.1, items, acc, sz=9.5, gap=7)
        x += 4.25
    footer(s)
    notes(s, "Walk left→right: what it is, why it wins, what is novel. "
             "Punchlines: γ=0.55 dedup math · 0.06–0.88 distractor band · ₹0 recurring.")

# ═══════════════ SLIDE 3 — TECHNICAL APPROACH ═══════════════
def slide3():
    s = new_slide()
    header(s, "TECHNICAL APPROACH", "03 / 06", BLUE)
    pill(s, 9.05, 0.72, 1.22, 0.34, SURF2, "3 PACKAGES", BLUE, 8.5)
    pill(s, 10.37, 0.72, 1.22, 0.34, SURF2, "0 CLOUD DEPS", CYAN, 8.5)
    pill(s, 11.69, 0.72, 1.29, 0.34, SURF2, "72/72 TESTS ✓", GREEN, 8.5)
    # LEFT — tech stack
    card(s, 0.35, 1.62, 6.1, 4.83)
    tbox(s, 0.55, 1.78, 5.7, 0.28, [P([R("① Technologies to be used ", 12.5, WHITE, True),
        R("(languages · frameworks · hardware)", 9.5, MUTED, False, True)])])
    rows = [
        ("Backend Core", "Python 3.10+ · Flask REST · SQLite (WAL) — ultra-lean: only 3 runtime packages", BLUE),
        ("Semantic Vectors", "TF-IDF (1–2 n-grams) → TruncatedSVD 96-dim LSA → L2 norm — <0.3 s startup, 100% offline CPU", CYAN),
        ("Pluggable AI (Tri-Tier)", "Gemini Flash (cloud) ↔ Ollama qwen2.5-coder:7b (local GPU) ↔ deterministic rule-NLP · .last_engine memory", GREEN),
        ("Document Engine", "stdlib zipfile + OpenXML — parses DOCX/PPTX; generates official MoSPI Word (.docx) papers", AMBER),
        ("Frontend", "Vanilla HTML5 · CSS3 · native JS SPA — zero npm builds; hand-crafted mathematical SVG charts", BLUE),
        ("Evaluator Access", "binds 0.0.0.0:5000 + auto Wi-Fi QR (WIFI_QR_CODE.png) → instant multi-device trial on judges' phones", CYAN)]
    y = 2.18
    for i, (k, v, col) in enumerate(rows):
        card(s, 0.55, y, 5.7, 0.6, SURF2 if i % 2 == 0 else SURFACE, LINE, rad=0.12)
        tbox(s, 0.68, y + 0.06, 1.62, 0.5, [P([R(k, 9, col, True)], line=0.95)])
        tbox(s, 2.34, y + 0.055, 3.82, 0.52, [P([R(v, 8.5, BODY)], line=1.0)])
        y += 0.665
    # RIGHT — flowcharts
    card(s, 6.6, 1.62, 6.38, 4.83)
    tbox(s, 6.8, 1.78, 6.0, 0.28, [P([R("② Methodology and process for implementation ", 12.5, WHITE, True),
        R("(Flow Charts · Prototype)", 9.5, MUTED, False, True)])])
    tbox(s, 6.8, 2.1, 6.0, 0.2, [P([R("CLOSED-LOOP ARCHITECTURE PIPELINE", 9.5, CYAN, True)])])
    flow(s, 6.8, 2.32, 5.98, ["Service Records", "6-Signal Profiler", "Multi-Target Gap Engine",
                              "Submodular Recommender", "Sequenced iGOT · NSSTA Pathways"], CYAN)
    tbox(s, 6.8, 4.32, 6.0, 0.2, [P([R("DOCUMENT-TO-ASSESSMENT PIPELINE", 9.5, AMBER, True)])])
    flow(s, 6.8, 4.54, 5.98, ["Official Manual (.pdf/.docx/.pptx)", "NLP Sentence Scorer",
                              "Mid-Band Distractor Filter", "Instant Quiz · Word (.docx) Export",
                              "Closed-Loop Profile Write-Back"], AMBER)
    # Verification strip
    card(s, 0.35, 6.58, 12.63, 0.44, SURF2, GREEN, rad=0.3, lw=1.25)
    tbox(s, 0.55, 6.6, 12.23, 0.4, [P([R("✔ PRODUCTION VERIFICATION   ", 10.5, GREEN, True),
        R("72-test automated suite · 10 subsystems · 100% pass rate · Exit Code 0", 10.5, WHITE, True)],
        align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.MIDDLE)
    footer(s)
    notes(s, "Only 3 packages = instant air-gap credibility. Trace both pipelines top-down; "
             "close on 72/72 tests, Exit Code 0.")

# ═══════════════ SLIDE 4 — FEASIBILITY AND VIABILITY ═══════════════
def slide4():
    s = new_slide()
    header(s, "FEASIBILITY AND VIABILITY", "04 / 06", GREEN,
           sub="De-risked by design — every risk ships with a working, mathematically-backed counter-measure.")
    # Row 1 — feasibility
    card(s, 0.35, 1.62, 12.63, 1.72)
    rect(s, 0.49, 1.76, 12.35, 0.05, GREEN)
    tbox(s, 0.55, 1.9, 12.2, 0.28, [P([R("① Analysis of the feasibility of the idea", 13, GREEN, True)])])
    cols = [("Zero Infrastructure Overhead", "No paid vector DBs or GPU clusters — runs on standard government desktops & air-gapped intranets."),
            ("National Standards Aligned", "NCF-OS (MoSPI) · UN GSCF (UNECE) · Mission Karmayogi schemas built into the core data layer."),
            ("Production-Grade Prototype", "14 job roles · 72 synthetic officials · 70 pre-mapped courses — demonstrable to the jury today.")]
    x = 0.55
    for ld, bd in cols:
        tbox(s, x, 2.28, 3.95, 0.95, [P([R("▸ ", 10, GREEN, True), R(ld + "  ", 10, WHITE, True),
                                         R(bd, 9, BODY)], line=1.08)])
        x += 4.13
    # Row 2 — risks vs mitigations
    card(s, 0.35, 3.5, 6.1, 3.45)
    rect(s, 0.49, 3.64, 5.82, 0.05, AMBER)
    tbox(s, 0.55, 3.78, 5.7, 0.28, [P([R("⚠  ② Potential challenges and risks", 13, AMBER, True)])])
    bullets(s, 0.55, 4.14, 5.7, 2.4, [
        ("Air-Gapped Intranets", "cloud LLMs (OpenAI / Claude) barred by data-sovereignty & privacy mandates."),
        ("Subjective Self-Rating Bias", "officers over- or under-estimate their own proficiencies."),
        ("Curriculum Redundancy", "repetitive recommendations re-teaching identical foundations."),
        ("Unstructured Service Records", "noisy, non-standard legacy assignment descriptions.")],
        AMBER, sz=9.5, gap=8)
    tbox(s, 0.55, 6.6, 5.7, 0.24, [P([R("Risk register maps 1:1 onto the mitigation stack ▶",
        8.5, MUTED, False, True)])])
    card(s, 6.6, 3.5, 6.38, 3.45)
    rect(s, 6.74, 3.64, 6.1, 0.05, BLUE)
    tbox(s, 6.8, 3.78, 6.0, 0.28, [P([R("✔  ③ Strategies for overcoming these challenges", 13, BLUE, True)])])
    bullets(s, 6.8, 4.14, 5.98, 2.7, [
        ("Dual-Engine Architecture", "local GPU (Ollama) or 100% deterministic NLP pipeline → zero internet needed."),
        ("Empirical Damping Formula", "self-ratings regressed: 62% inferred + 38% self; superseded by objective quiz scores (75% weight)."),
        ("Decaying Residual Gap (γ = 0.55)", "addressed skills discounted → forces diverse, unaddressed competency picks."),
        ("Latent Semantic Indexing", "TruncatedSVD matches messy text to competencies without exact keyword matches."),
        ("Automated Verification", "72-test suite · 10 subsystems · 100% pass (Exit Code 0).")],
        BLUE, sz=9.5, gap=6)
    footer(s)
    notes(s, "Pre-empt jury doubts: offline LLM fallback, bias damping math, dedup via γ-decay, "
             "LSI for messy legacy records.")

# ═══════════════ SLIDE 5 — IMPACT AND BENEFITS ═══════════════
def slide5():
    s = new_slide()
    header(s, "IMPACT AND BENEFITS", "05 / 06", AMBER,
           sub="From 15,000+ individual careers to national GDP accuracy — impact compounds at every level.")
    # LEFT — target audience
    card(s, 0.35, 1.62, 6.35, 4.7)
    rect(s, 0.49, 1.76, 6.07, 0.05, CYAN)
    tbox(s, 0.55, 1.9, 6.0, 0.28, [P([R("① Potential impact on the target audience", 13, CYAN, True)])])
    tbox(s, 0.55, 2.24, 6.0, 0.22, [P([R("◆  FOR 15,000+ STATISTICAL OFFICERS (LEARNERS)", 9.5, CYAN, True)])])
    bullets(s, 0.55, 2.5, 5.95, 1.6, [
        ("Readiness at a Glance", "instant competency visibility for current cadre posts & the promotion ladder."),
        ("40+ Hours Saved / Officer / Year", "de-duplicated roadmaps eliminate wasted duplicate training."),
        ("Merit, Verified", "transparent skill proof via objective bilingual on-demand assessments.")],
        CYAN, sz=9.5, gap=6)
    tbox(s, 0.55, 4.2, 6.0, 0.22, [P([R("◆  FOR MoSPI & NSSTA LEADERSHIP (MANAGEMENT)", 9.5, BLUE, True)])])
    bullets(s, 0.55, 4.46, 5.95, 1.8, [
        ("Zero Manual Nominations", "subjective training picks eliminated end-to-end."),
        ("Live Divisional Skill Heatmaps", "flags e.g. low Python proficiency in industrial-statistics units instantly."),
        ("Auto-Issued Certificates", "GoI Competency Evaluation Certificates with cryptographic UIDs → straight into service books.")],
        BLUE, sz=9.5, gap=6)
    # RIGHT — national benefits
    card(s, 6.85, 1.62, 6.13, 4.7)
    rect(s, 6.99, 1.76, 5.85, 0.05, GREEN)
    tbox(s, 6.99, 1.9, 5.85, 0.28, [P([R("② Benefits of the solution (social, economic,", 12.5, GREEN, True)])])
    tbox(s, 6.99, 2.14, 5.85, 0.28, [P([R("environmental, etc.) — National & Governance", 12.5, GREEN, True)])])
    pill(s, 6.99, 2.5, 2.9, 0.3, SURF2, "NATIONAL & GOVERNANCE LENS", GREEN, 8.5, line=GREEN)
    bullets(s, 6.99, 2.94, 5.85, 3.3, [
        ("Economic & Fiscal", "Capacity Planning Commissioning List ranks every rupee by competency uplift — ₹0 recurring software fees."),
        ("Administrative Governance", "Mission Karmayogi accelerated: “Rules-based” → “Roles- & Competency-based” administration."),
        ("National Policy Impact", "sharper, faster GDP · CPI · PLFS · IIP releases built on verified workforce competence."),
        ("Operational Productivity", "weeks of manual survey-training coordination → automated document-to-assessment in <2 seconds.")],
        GREEN, sz=10, gap=9)
    # KPI strip
    kx = 0.35
    for txt, col in [("15,000+ OFFICERS", CYAN), ("40+ HRS SAVED / YR", GREEN),
                     ("< 2 s ASSESSMENT GEN", AMBER), ("₹0 RECURRING COST", BLUE)]:
        pill(s, kx, 6.45, 3.03, 0.5, SURF2, txt, col, 10.5, line=col); kx += 3.2
    footer(s)
    notes(s, "Quantify relentlessly: 40+ hrs/officer/yr · <2 s exam generation · ₹0 recurring · "
             "tie benefits to GDP/CPI/PLFS accuracy.")

# ═══════════════ SLIDE 6 — RESEARCH AND REFERENCES ═══════════════
def slide6():
    s = new_slide()
    header(s, "RESEARCH AND REFERENCES", "06 / 06", BLUE,
           sub="Details / Links of the reference and research work")
    boxes = [
        ("GOVERNMENT MANDATES & NATIONAL STANDARDS", AMBER, [
            ("Mission Karmayogi — NPCSCB", "National Programme for Civil Services Capacity Building · DoPT, Government of India."),
            ("NCF-OS", "National Competency Framework for Official Statistics · MoSPI & NSSTA."),
            ("UN GSCF", "UN Generic Statistician Competency Framework · UNECE, United Nations.")]),
        ("ALGORITHMIC & PEDAGOGICAL FOUNDATIONS", BLUE, [
            ("Deerwester, S., et al. (1990)", "Indexing by Latent Semantic Analysis (TF-IDF + TruncatedSVD) · Journal of the American Society for Information Science."),
            ("Krause, A. & Golovin, D. (2014)", "Submodular Function Maximization — course recommendation & active learning."),
            ("Bloom, B. S. (1956)", "Taxonomy of Educational Objectives — classification of educational goals.")]),
        ("PLATFORMS, APIs & REGULATORY COMPLIANCE", CYAN, [
            ("iGOT Karmayogi Platform", "API architecture & course taxonomy · DoPT, GoI — igotkarmayogi.gov.in"),
            ("NSSTA Training Calendar & TPAC Compendium", "Ministry of Statistics and Programme Implementation (MoSPI)."),
            ("DPDP Act, 2023 · MeghRaj Cloud Guidelines", "MeitY, Government of India — data-protection & cloud-security compliance.")])]
    x = 0.35
    for title, acc, refs in boxes:
        card(s, x, 1.7, 4.13, 4.6)
        rect(s, x + 0.14, 1.84, 3.85, 0.05, acc)
        tbox(s, x + 0.22, 2.0, 3.69, 0.5, [P([R(title, 11, acc, True)], line=1.02)])
        paras = []
        for lead, body in refs:
            paras.append(P([R("● ", 9.5, acc, True), R(lead, 10, WHITE, True)], after=1))
            paras.append(P([R(body, 8.5, BODY)], after=9, line=1.05))
        tbox(s, x + 0.22, 2.62, 3.69, 3.5, paras)
        x += 4.25
    card(s, 0.35, 6.45, 12.63, 0.46, SURF2, BLUE, rad=0.3, lw=1.25)
    tbox(s, 0.55, 6.47, 12.23, 0.42, [P([R("Sources verified via Elsevier · ScienceDirect · UNECE · DoPT · MoSPI · MeitY portals — "
        "full technical dossier: NIRVANS_SYSTEM_REPORT.md", 9.5, BODY)], align=PP_ALIGN.CENTER)],
        anchor=MSO_ANCHOR.MIDDLE)
    footer(s)
    notes(s, "Standards-first: NPCSCB, NCF-OS, GSCF · Classics: LSA, Submodular, Bloom · "
             "Compliance: DPDP 2023, MeghRaj.")

# ── BUILD ───────────────────────────────────────────────────────────
slide1(); slide2(); slide3(); slide4(); slide5(); slide6()
prs.save("SIH2026_NIRVANA_Pitch_Deck.pptx")
import sys
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
print("[SUCCESS] Saved: SIH2026_NIRVANA_Pitch_Deck.pptx - exactly 6 slides.")
print("  Next: File -> Export -> PDF (SIH portal accepts PDF only).")

