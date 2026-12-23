"""
NIRVANA — SIH 2026 Pitch Deck Generator
Team Nirvans | PS: SIH26101 | 6 Slides | Dark Gov-Tech Theme
Run:  python nirvana_deck.py   ->   NIRVANA_SIH26101_Pitch_Deck.pptx
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# ---------------- THEME ----------------
BG     = RGBColor(0x0F, 0x17, 0x2A)   # Dark Slate
CARD   = RGBColor(0x1E, 0x29, 0x3B)   # Surface
BORDER = RGBColor(0x33, 0x41, 0x55)
BLUE   = RGBColor(0x4F, 0x8C, 0xFF)   # Electric Blue
CYAN   = RGBColor(0x22, 0xD3, 0xEE)
GREEN  = RGBColor(0x34, 0xD3, 0x99)
AMBER  = RGBColor(0xFB, 0xBF, 0x24)
WHITE  = RGBColor(0xF1, 0xF5, 0xF9)
LIGHT  = RGBColor(0xCB, 0xD5, 0xE1)
GRAY   = RGBColor(0x94, 0xA3, 0xB8)
BODY, MONO = "Segoe UI", "Consolas"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]

# ---------------- HELPERS ----------------
def R(t, c, b=False, s=11, f=BODY, i=False): return (t, c, b, s, f, i)
def P(runs, align=PP_ALIGN.LEFT, sb=0, sa=0, ls=1.0):
    return {"runs": runs, "align": align, "sb": sb, "sa": sa, "ls": ls}

def _fill(tf, paras):
    for i, p in enumerate(paras):
        par = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        par.alignment, par.space_before = p["align"], Pt(p["sb"])
        par.space_after, par.line_spacing = Pt(p["sa"]), p["ls"]
        for (t, c, b, s, f, it) in p["runs"]:
            r = par.add_run(); r.text = t
            r.font.color.rgb, r.font.bold = c, b
            r.font.size, r.font.name, r.font.italic = Pt(s), f, it

def T(slide, x, y, w, h, paras, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    _fill(tf, paras); return tb

def rect(slide, x, y, w, h, fill, line=None, lw=1.0, radius=None):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if radius is not None else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h))
    if radius is not None: shp.adjustments[0] = radius
    shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line is None: shp.line.fill.background()
    else: shp.line.color.rgb, shp.line.width = line, Pt(lw)
    shp.shadow.inherit = False
    return shp

def card(slide, x, y, w, h, accent=None):
    rect(slide, x, y, w, h, CARD, BORDER, 1, radius=0.045)
    if accent: rect(slide, x + 0.14, y + 0.09, w - 0.28, 0.05, accent, radius=0.5)

def chip(slide, x, y, w, h, paras, border=BORDER, fill=CARD, radius=0.5):
    shp = rect(slide, x, y, w, h, fill, border, 1.1, radius=radius)
    tf = shp.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.08)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    _fill(tf, paras); return shp

def header(slide, idx, title, sub=None, accent=BLUE):
    T(slide, 0.45, 0.24, 12.4, 0.24,
      [P([R(f"SLIDE {idx} / 6", accent, True, 10, MONO),
          R("   |   SIH 2026   |   TEAM NIRVANS   |   SIH26101", GRAY, False, 10, MONO)])])
    T(slide, 0.45, 0.50, 12.4, 0.52, [P([R(title, WHITE, True, 26)])])
    rect(slide, 0.47, 1.06, 1.7, 0.045, accent)
    if sub: T(slide, 0.45, 1.10, 12.4, 0.28, [P([R(sub, GRAY, False, 11.5, i=True)])])

def footer(slide, n):
    T(slide, 0.45, 7.14, 8, 0.22,
      [P([R("NIRVANA", BLUE, True, 8.5, MONO),
          R("  |  Team Nirvans  |  MoSPI / DIID  |  Mission Karmayogi", GRAY, False, 8.5, MONO)])])
    T(slide, 10.88, 7.14, 2.0, 0.22,
      [P([R(f"SLIDE {n} / 6", GRAY, False, 8.5, MONO)], align=PP_ALIGN.RIGHT)])

def new_slide():
    s = prs.slides.add_slide(BLANK)
    s.background.fill.solid(); s.background.fill.fore_color.rgb = BG
    return s

def bullets(slide, x, y, w, h, items, accent, sl=10, sb_=9, gap=8):
    paras = [P([R(a + " — ", accent, True, sl), R(b, LIGHT, False, sb_)], sb=gap, ls=1.04)
             for a, b in items]
    T(slide, x, y, w, h, paras)

# ============ SLIDE 1 — TITLE ============
def slide1():
    s = new_slide()
    chips = [("SMART INDIA HACKATHON 2026", BLUE, 3.35),
             ("SOFTWARE CATEGORY", GREEN, 2.35), ("PS ID: SIH26101", AMBER, 2.05)]
    x = (13.333 - (sum(w for _, _, w in chips) + 0.5)) / 2
    for txt, c, w in chips:
        chip(s, x, 0.55, w, 0.42, [P([R(txt, c, True, 11, MONO)])], border=c); x += w + 0.25
    T(s, 0, 1.06, 13.333, 0.9, [P([R("N I R V A N A", BLUE, True, 50)], align=PP_ALIGN.CENTER)])
    T(s, 1.2, 1.97, 10.93, 0.64,
      [P([R("AI-Enabled Skill Intelligence & Closed-Loop Adaptive Learning Platform "
            "for India's Official Statistical System", LIGHT, False, 15.5, i=True)],
         align=PP_ALIGN.CENTER)])
    card(s, 0.45, 2.72, 12.43, 2.44, CYAN)
    T(s, 0.75, 2.87, 11.8, 0.26,
      [P([R("OFFICIAL PROBLEM STATEMENT — EVALUATION METADATA", CYAN, True, 10.5, MONO)])])
    rows = [("PROBLEM STATEMENT ID", "SIH26101"),
            ("PROBLEM STATEMENT TITLE", "Smart Civil Service Competency Mapping, Dynamic "
             "Skill-Gap Remediation & Predictive Training Intelligence"),
            ("MINISTRY / ORGANIZATION", "Ministry of Statistics and Programme Implementation (MoSPI) / DIID"),
            ("THEME", "Smart Education / Civil Service Governance / Mission Karmayogi"),
            ("PS CATEGORY", "Software          TEAM NAME:  Nirvans")]
    T(s, 0.75, 3.22, 11.8, 1.85,
      [P([R(l + "    ", CYAN, True, 10), R(v, WHITE, False, 10.5)], sb=5, ls=1.05) for l, v in rows])
    chip(s, 0.9, 5.34, 11.53, 0.9,
         [P([R("TAGLINE", AMBER, True, 9, MONO)], align=PP_ALIGN.CENTER, sa=3),
          P([R('"Transitioning Civil Service Capacity Building from Rules-Based Nominations '
               'to Roles-Based Competency under Mission Karmayogi"', LIGHT, False, 12.5, i=True)],
             align=PP_ALIGN.CENTER)], border=AMBER, radius=0.14)
    badges = [("45", "OFFICIAL COMPETENCIES", BLUE), ("70", "INTEGRATED PROGRAMMES", CYAN),
              ("6-SIGNAL", "COMPETENCY PROFILER", GREEN), ("100%", "OFFLINE AIR-GAPPED", AMBER)]
    x = 0.49
    for v, l, c in badges:
        chip(s, x, 6.38, 2.95, 0.62,
             [P([R(v, c, True, 15)], align=PP_ALIGN.CENTER, sa=1),
              P([R(l, GRAY, False, 8, MONO)], align=PP_ALIGN.CENTER)], border=c)
        x += 3.15
    footer(s, 1)

# ============ SLIDE 2 — PROPOSED SOLUTION ============
def slide2():
    s = new_slide()
    header(s, 2, "PROPOSED SOLUTION", "Describe your Idea / Solution / Prototype", BLUE)
    data = [
      (BLUE, "CARD 1 — DETAILED EXPLANATION OF THE PROPOSED SOLUTION", [
        ("Domain-Specific AI Ecosystem", "Purpose-built for MoSPI, NSO, NSSTA & State DES to "
         "operationalize Mission Karmayogi capacity building."),
        ("6-Signal Competency Profiler", "Tenure curves + qualifications + assignment-text NLP + "
         "training history + damped self-ratings + test scores \u2192 explainable 0\u20135 proficiency "
         "across 45 competencies."),
        ("Two-Stage Submodular Recommender", "Sequenced Foundation \u2192 Intermediate \u2192 Advanced "
         "pathways from 70 iGOT Karmayogi & NSSTA programmes."),
        ("Closed-Loop Assessment & Word (.docx) Engine", "Ingests manuals (.docx/.pptx/.pdf/.txt) "
         "\u2192 bilingual quizzes \u2192 auto-grades \u2192 writes verified skills back \u2192 exports "
         "official MoSPI .docx exams. Zero dependencies.")]),
      (CYAN, "CARD 2 — HOW IT ADDRESSES THE PROBLEM", [
        ("Eliminates Training Mismatch", "Multi-target gap vectors vs Current Cadre Role + "
         "Promotional Ladder + Strategic Division Priorities \u2014 not seniority."),
        ("Kills \u201cDuplicate Course Syndrome\u201d", "Mathematically prevents redundant "
         "recommendations \u2014 no more repeated beginner-Python assignments."),
        ("Guarantees Sovereign Air-Gap", "100% offline on secure government servers. Zero external "
         "cloud APIs. Zero recurring costs."),
        ("Bridges Digital & Physical Exams", "In-browser testing + 1-click MoSPI .docx exam papers "
         "& answer keys for field training centres.")]),
      (GREEN, "CARD 3 — INNOVATION AND UNIQUENESS OF THE SOLUTION", [
        ("Tenure Absorption Asymmetry", "AI / ML / Cloud absorb only ~30% via tenure \u2014 honestly "
         "surfaces digital gaps in senior cadres."),
        ("Submodular Residual Gap Optimization", "Addressed gaps decay (\u03b3 = 0.55) per selection "
         "\u2192 maximizes competency uplift per learning hour."),
        ("Mid-Similarity Distractor Generation", "0.06 \u2264 cosine similarity \u2264 0.88 \u2014 no "
         "obvious giveaways, no confusing synonyms."),
        ("Zero-Dependency Document Engineering", "Pure stdlib zipfile + OpenXML \u2192 "
         "publication-ready .docx exams without Microsoft Office.")])]
    x = 0.45
    for accent, title, items in data:
        card(s, x, 1.42, 3.99, 5.62, accent)
        T(s, x + 0.22, 1.66, 3.55, 0.56, [P([R(title, accent, True, 11)], ls=1.0)])
        bullets(s, x + 0.22, 2.30, 3.55, 4.6, items, accent, sl=10, sb_=9, gap=8)
        x += 4.22
    footer(s, 2)

# ============ SLIDE 3 — TECHNICAL APPROACH ============
def slide3():
    s = new_slide()
    header(s, 3, "TECHNICAL APPROACH", None, CYAN)
    T(s, 0.45, 1.16, 6.0, 0.26,
      [P([R("1.  TECHNOLOGIES TO BE USED ", CYAN, True, 11),
          R("(Languages, Frameworks, Hardware)", GRAY, False, 9.5)])])
    card(s, 0.45, 1.48, 5.55, 5.44, CYAN)
    tech = [("Backend Core", "Python 3.10+ \u2022 Flask REST API \u2022 SQLite (Write-Ahead Logging) "
             "\u2014 ultra-lean, only 3 runtime packages."),
            ("Semantic Vector Space", "TF-IDF (1\u20132 n-grams) + TruncatedSVD (96-dim LSA) + L2 "
             "norm \u2014 sub-0.3s startup, 100% offline CPU."),
            ("Tri-Tier Pluggable AI Engine", "Cloud Gemini Flash \u21c4 Local Ollama "
             "qwen2.5-coder:7b \u21c4 Deterministic NLP (.last_engine memory)."),
            ("Zero-Dependency Document Engine", "stdlib zipfile + OpenXML templating \u2014 "
             "DOCX/PPTX ingestion \u2192 MoSPI .docx exam generation."),
            ("Frontend Stack", "Vanilla HTML5 \u2022 Semantic CSS3 \u2022 Native-JS SPA \u2022 "
             "hand-crafted SVG charts \u2014 zero npm build tools."),
            ("Dual-Interface & Mobile QR Trial", "Binds 0.0.0.0:5000 + auto Wi-Fi QR "
             "(WIFI_QR_CODE.png) \u2014 instant multi-device evaluator testing.")]
    paras = []
    for layer, desc in tech:
        paras.append(P([R(layer, CYAN, True, 10)], sb=8, sa=1))
        paras.append(P([R(desc, LIGHT, False, 9)], ls=1.05))
    T(s, 0.72, 1.70, 5.05, 5.1, paras)
    T(s, 6.25, 1.16, 6.6, 0.26,
      [P([R("2.  METHODOLOGY & PROCESS FOR IMPLEMENTATION", CYAN, True, 11)])])
    flows = [(1.48, "PIPELINE A — CLOSED-LOOP ARCHITECTURE",
              ["Service Records", "6-Signal Profiler", "Multi-Target Gap Engine",
               "Submodular Recommender", "Sequenced iGOT / NSSTA Pathways"]),
             (3.76, "PIPELINE B — DOCUMENT-TO-ASSESSMENT",
              ["Official Manual (.pdf / .docx)", "NLP Sentence Scorer", "Mid-Band Distractor Band",
               "Instant Quiz / Word (.docx) Export", "Closed-Loop Profile Write-Back"])]
    for py, label, steps in flows:
        card(s, 6.25, py, 6.63, 2.14, CYAN)
        T(s, 6.50, py + 0.11, 6.1, 0.24, [P([R(label, WHITE, True, 10.5)])])
        cy = py + 0.43
        for j, stp in enumerate(steps):
            chip(s, 7.30, cy, 4.55, 0.235,
                 [P([R(f"{j+1}  ", CYAN, True, 9, MONO), R(stp, LIGHT, False, 9.5)])], border=CYAN)
            if j < 4:
                T(s, 7.30, cy + 0.235, 4.55, 0.105,
                  [P([R("\u25bc", CYAN, True, 8)], align=PP_ALIGN.CENTER)])
            cy += 0.34
    chip(s, 6.25, 6.06, 6.63, 0.6,
         [P([R("\u2714 PRODUCTION VERIFICATION   ", GREEN, True, 10.5),
             R("72-Test Suite \u2022 10 Subsystems \u2022 100% Pass \u2022 Exit Code 0",
               WHITE, True, 10.5, MONO)], align=PP_ALIGN.CENTER)], border=GREEN, radius=0.14)
    footer(s, 3)

# ============ SLIDE 4 — FEASIBILITY AND VIABILITY ============
def slide4():
    s = new_slide()
    header(s, 4, "FEASIBILITY AND VIABILITY", None, GREEN)
    T(s, 0.45, 1.14, 12.4, 0.26,
      [P([R("\u2714  1. ANALYSIS OF THE FEASIBILITY OF THE IDEA", GREEN, True, 11.5)])])
    feas = [("Zero Infrastructure Overhead", "No paid vector DBs / GPU clusters \u2014 runs on "
             "standard govt desktops & air-gapped intranets."),
            ("National Standards Aligned", "NCF-OS (MoSPI) \u2022 UN GSCF (UNECE) \u2022 Mission "
             "Karmayogi schemas \u2014 fully compliant."),
            ("Production-Grade Prototype", "14 roles (Field Investigator \u2192 DG) \u2022 72 "
             "synthetic civil servants \u2022 70 pre-mapped courses.")]
    x = 0.45
    for t, d in feas:
        card(s, x, 1.44, 3.99, 1.26, GREEN)
        T(s, x + 0.2, 1.58, 3.6, 1.0,
          [P([R(t, GREEN, True, 10.5)], sa=2), P([R(d, LIGHT, False, 8.8)], ls=1.04)])
        x += 4.22
    T(s, 0.45, 2.86, 12.4, 0.26,
      [P([R("\u26a0  2. POTENTIAL CHALLENGES AND RISKS", AMBER, True, 11.5)])])
    risks = [("Air-Gapped Intranets", "No commercial cloud LLMs (OpenAI / Claude) \u2014 "
              "data-sovereignty mandates."),
             ("Self-Rating Bias", "Officers over- / under-estimate their own proficiencies."),
             ("Curriculum Redundancy", "Repeated courses teaching the same foundational material."),
             ("Unstructured Records", "Noisy legacy assignment text in service books.")]
    x = 0.45
    for t, d in risks:
        card(s, x, 3.16, 2.96, 1.12, AMBER)
        T(s, x + 0.18, 3.28, 2.6, 0.94,
          [P([R(t, AMBER, True, 9.8)], sa=2), P([R(d, LIGHT, False, 8.6)], ls=1.03)])
        x += 3.152
    T(s, 0.45, 4.42, 12.4, 0.26,
      [P([R("\u00bb  3. STRATEGIES FOR OVERCOMING THESE CHALLENGES", BLUE, True, 11.5),
          R("   (Risk \u2192 Mitigation Matrix)", GRAY, False, 9.5)])])
    card(s, 0.45, 4.72, 12.43, 2.2, BLUE)
    strat = [("Air-Gapped Intranets", "Dual-Engine Architecture \u2014 local GPU model (Ollama) or "
              "100% deterministic NLP. Zero internet."),
             ("Self-Rating Bias", "Empirical Damping \u2014 62% inferred + 38% self; superseded by "
              "quiz scores (75% test weight)."),
             ("Curriculum Redundancy", "Decaying Residual Gap Matrix (\u03b3 = 0.55) \u2014 forces "
              "diverse, unaddressed competencies."),
             ("Unstructured Service Records", "Latent Semantic Indexing \u2014 TruncatedSVD matches "
              "messy text without exact keywords."),
             ("ALL RISKS", "Automated Verification \u2014 72 tests \u2022 10 subsystems \u2022 100% "
              "pass \u2022 Exit Code 0.")]
    T(s, 0.75, 4.90, 11.85, 1.95,
      [P([R("\u25b8 ", BLUE, True, 10), R(a, AMBER, True, 10), R("   \u2192   ", GRAY, True, 10),
          R(b, LIGHT, False, 9.6)], sb=6, ls=1.03) for a, b in strat])
    footer(s, 4)

# ============ SLIDE 5 — IMPACT AND BENEFITS ============
def slide5():
    s = new_slide()
    header(s, 5, "IMPACT AND BENEFITS", None, GREEN)
    kpis = [("15,000+", "STATISTICAL OFFICERS", BLUE), ("40+ hrs", "SAVED / OFFICER / YEAR", GREEN),
            ("< 2 sec", "DOCUMENT \u2192 EXAM", CYAN), ("\u20b9 0", "RECURRING SOFTWARE COST", AMBER)]
    x = 0.45
    for v, l, c in kpis:
        chip(s, x, 1.16, 2.96, 0.88,
             [P([R(v, c, True, 17)], align=PP_ALIGN.CENTER, sa=2),
              P([R(l, GRAY, False, 7.6, MONO)], align=PP_ALIGN.CENTER)], border=c, radius=0.12)
        x += 3.152
    card(s, 0.45, 2.24, 6.0, 4.7, BLUE)
    T(s, 0.68, 2.40, 5.55, 0.3,
      [P([R("1.  POTENTIAL IMPACT ON TARGET AUDIENCE", BLUE, True, 11.5)])])
    learn = [("Instant Readiness Visibility", "competency readiness for current cadre posts & "
              "promotion ladders."),
             ("De-Duplicated Roadmaps", "saves 40+ hours of wasted training time per officer annually."),
             ("Merit-Based Verification", "objective, bilingual, on-demand skill assessments.")]
    mgmt = [("Zero Subjective Nominations", "eliminates manual, seniority-driven training selection."),
            ("Real-Time Skill Heatmaps", "e.g., low Python proficiency in industrial-statistics units."),
            ("Auto GoI Certificates", "Competency Evaluation Certificates with cryptographic UIDs "
             "for service books.")]
    paras = [P([R("\u25b6 For 15,000+ Statistical Officers (Learners)", WHITE, True, 10.2)], sb=8)]
    paras += [P([R("\u2022 " + a + " \u2014 ", BLUE, True, 9.3), R(b, LIGHT, False, 9)], sb=4, ls=1.03)
              for a, b in learn]
    paras.append(P([R("\u25b6 For MoSPI & NSSTA Leadership (Management)", WHITE, True, 10.2)], sb=10))
    paras += [P([R("\u2022 " + a + " \u2014 ", BLUE, True, 9.3), R(b, LIGHT, False, 9)], sb=4, ls=1.03)
              for a, b in mgmt]
    T(s, 0.68, 2.78, 5.55, 4.05, paras)
    card(s, 6.88, 2.24, 6.0, 4.7, GREEN)
    T(s, 7.11, 2.40, 5.55, 0.3,
      [P([R("2.  NATIONAL & GOVERNANCE BENEFITS", GREEN, True, 11.5)])])
    nat = [("Economic & Fiscal Value", "Capacity Planning Commissioning List ranks courses by "
            "competency uplift per rupee. Zero recurring fees."),
           ("Administrative Governance", "Accelerates Mission Karmayogi \u2014 Rules-Based \u2192 "
            "Roles- & Competency-Based administration."),
           ("National Policy Impact", "Sharper, faster GDP \u2022 CPI \u2022 PLFS \u2022 IIP via "
            "verified workforce competence."),
           ("Operational Productivity", "Weeks of manual survey-training coordination \u2192 "
            "automated doc-to-assessment in < 2 seconds.")]
    T(s, 7.11, 2.78, 5.55, 4.05,
      [P([R("\u25b8 " + a + " \u2014 ", GREEN, True, 10), R(b, LIGHT, False, 9.6)], sb=8, ls=1.05)
       for a, b in nat])
    footer(s, 5)

# ============ SLIDE 6 — RESEARCH AND REFERENCES ============
def slide6():
    s = new_slide()
    header(s, 6, "RESEARCH AND REFERENCES", None, GREEN)
    boxes = [
      (BLUE, "BOX 1 — GOVERNMENT MANDATES & NATIONAL STANDARDS", [
        ("1.1", "Mission Karmayogi \u2014 National Programme for Civil Services Capacity Building "
         "(NPCSCB), DoPT, Government of India."),
        ("1.2", "National Competency Framework for Official Statistics (NCF-OS), MoSPI & NSSTA."),
        ("1.3", "UN Generic Statistician Competency Framework (GSCF), United Nations Economic "
         "Commission for Europe (UNECE).")]),
      (CYAN, "BOX 2 — ALGORITHMIC & PEDAGOGICAL FOUNDATIONS", [
        ("2.1", "Deerwester, S., et al. (1990). Indexing by Latent Semantic Analysis (TruncatedSVD "
         "over TF-IDF). Journal of the American Society for Information Science."),
        ("2.2", "Krause, A., & Golovin, D. (2014). Submodular Function Maximization \u2014 course "
         "recommendation & active learning."),
        ("2.3", "Bloom, B. S. (1956). Taxonomy of Educational Objectives: The Classification of "
         "Educational Goals.")]),
      (GREEN, "BOX 3 — PLATFORMS, APIs & REGULATORY COMPLIANCE", [
        ("3.1", "iGOT Karmayogi Platform \u2014 API Architecture & Course Taxonomy, DoPT, GoI "
         "(igotkarmayogi.gov.in)."),
        ("3.2", "NSSTA Training Calendar & TPAC Compendium, Ministry of Statistics and Programme "
         "Implementation."),
        ("3.3", "Digital Personal Data Protection (DPDP) Act, 2023 & MeghRaj Cloud Security "
         "Guidelines, MeitY, Government of India.")])]
    y = 1.28
    for accent, title, refs in boxes:
        rect(s, 0.45, y, 12.43, 1.78, CARD, BORDER, 1, radius=0.045)
        rect(s, 0.45, y + 0.12, 0.075, 1.54, accent)
        T(s, 0.78, y + 0.14, 11.9, 0.28, [P([R(title, accent, True, 11, MONO)])])
        T(s, 0.78, y + 0.52, 11.85, 1.2,
          [P([R(f"[{n}]  ", accent, True, 10.5, MONO), R(t, LIGHT, False, 10.5)], sb=6, ls=1.05)
           for n, t in refs])
        y += 1.95
    footer(s, 6)

# ---------------- BUILD ----------------
slide1(); slide2(); slide3(); slide4(); slide5(); slide6()
OUT = "NIRVANA_SIH26101_Pitch_Deck.pptx"
prs.save(OUT)
print(f"[DONE] Saved: {OUT}  (6 slides, 16:9, dark gov-tech theme)")
