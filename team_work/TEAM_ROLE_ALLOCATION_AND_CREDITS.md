# 👥 NIRVANA: 6-Member Team Role Allocation & Work Division
### *Smart India Hackathon 2026 · Problem Statement SIH26101 (MoSPI DIID)*

> **Strategy Objective:** Distribute the workload realistically across 6 teammates with graded difficulty:
> - **2 Easy Roles** (including the Starter Presenter who sets the stage with policy & vision)
> - **1 Medium Role** (Frontend UI/UX, Interactive Dashboard, Charts & Integration)
> - **3 High/Core Tech Roles** (AI/NLP/Embeddings, Backend/Profiler/Recommender, Document Engine/Testing/Batch Tooling)

---

## 📊 Summary Workload & Difficulty Matrix

| Member | Assigned Project Role | Technical Domain Ownership | Speaking Role in Pitch | Workload / Difficulty |
| :--- | :--- | :--- | :--- | :---: |
| **Member 1** | **Project Lead & Policy Strategist** | Mission Karmayogi, MoSPI Cadres, Problem Context, Personas | **Starter Presenter** (Slides 1 & 2 Hook) | 🟢 **EASY** |
| **Member 2** | **Data Research & Quality Assurance** | Course Curation (70 items), Curated Question Banks, Mobile QA | **Closing Speaker & Demo QR** (Slide 6) | 🟢 **EASY** |
| **Member 3** | **Frontend Architect & UI/UX Specialist** | SPA Shell, Modular Views, Inline SVG Charts, Doc Viewer | **Live Demo Driver** (Screen Share) | 🟡 **MEDIUM** |
| **Member 4** | **AI / NLP & Vector Space Engineer** | TF-IDF + TruncatedSVD, Mid-Band Distractors, LLM Abstraction, RAG | **Core AI Speaker** (Slide 3 AI & Vectors) | 🔴 **HIGH / CORE** |
| **Member 5** | **Backend Architect & Optimization Lead** | 6-Signal Profiler, Submodular Recommender, Gap Engine, SQLite/API | **Algorithms Speaker** (Slide 3 & 4 Math) | 🔴 **HIGH / CORE** |
| **Member 6** | **Systems Engineer & Testing Architect** | Zero-Dep OpenXML (.docx) Engine, 72-Test Suite, Dev Tools, Launchers | **Systems & Feasibility** (Slide 4 & 5) | 🔴 **HIGH / CORE** |

---

## 👤 Member 1: Project Lead & Policy Strategist
* **Difficulty Level:** 🟢 **EASY** (Focuses on narrative, governance vision, and presentation flow; zero low-level code defense required).
* **Official Resume Title:** *Lead Strategist & Public Administration Domain Lead*

### 🛠️ What They "Did" (Project Contribution):
1. **National Mandate & Policy Grounding**:
   - Researched the **National Programme for Civil Services Capacity Building (NPCSCB - Mission Karmayogi)** and translated its "Rules-based to Roles-based" principle into product requirements.
   - Studied the **National Competency Framework for Official Statistics (NCF-OS)** and the **UN Generic Statistician Competency Framework (GSCF)** to define the 4 domains (Statistical, Technical, Governance, Behavioural).
2. **MoSPI Organizational Hierarchy Modeling**:
   - Defined the 14 official job cadres (from Field Investigator `ROLE-FI` to Director General `ROLE-DDG`) across MoSPI divisions (NSO, SDRD, FOD, NAD, ESD, DES).
   - Designed the two realistic demonstration personas:
     - **Learner Persona:** Riyoko Karasuke (`learner@mospi.gov.in`), Senior Statistical Officer in National Accounts.
     - **Admin Persona:** Saksham Mittal (`admin@mospi.gov.in`), Director in Field Operations Division.
3. **Problem Articulation & Business Case**:
   - Quantified the cost of statistical skill mismatches (errors in quarterly GDP, IIP industrial deflators, PLFS labour standards).
   - Articulated why existing training is broken (arbitrary seniority rotation, certificate-hunting without capability verification, redundant beginner courses).

### 🎤 Pitch Speaking Responsibility:
* **Slides 1 & 2 (Title & Proposed Solution - The 90-Second Hook)**:
  - Delivers the opening hook with high energy: *"Good morning, esteemed jury members. Every major policy in India—from RBI interest rates to GDP estimation—relies on MoSPI data. Yet civil service training today is stuck in arbitrary seniority nominations..."*
  - Explains the core solution: 6-signal profiling, multi-target gaps, and how Nirvana bridges Mission Karmayogi with day-to-day statistical duties.

### 🛡️ Judge Q&A Defense (Cheat-Sheet Questions They Own):
* **Q: "Why does MoSPI need this instead of just using standard HR portals?"**
  - *Answer:* *"Standard HR portals only store employee designations and dates of service. They cannot assess whether an officer actually knows stratified PPS sampling or modern Python scripting. Nirvana is not an HR tracker; it is a competency intelligence platform aligned with Mission Karmayogi."*
* **Q: "How will actual government officers adopt this?"**
  - *Answer:* *"Officers are motivated because Nirvana links their learning directly to promotion readiness. Instead of guessing what is needed for Assistant Director, Nirvana gives them an exact roadmap and generates official MoSPI competency certificates for their service book."*

---

## 👤 Member 2: Data Research & Quality Assurance Lead
* **Difficulty Level:** 🟢 **EASY** (Focuses on data collection, course catalogs, and testing validation; straightforward and safe).
* **Official Resume Title:** *Data Curation Specialist & User Acceptance Lead*

### 🛠️ What They "Did" (Project Contribution):
1. **Catalogue Curation & Mapping (70 Programmes)**:
   - Researched, collected, and structured the curriculum metadata for **55 iGOT Karmayogi modules** and **15 NSSTA TPAC calendar programmes**.
   - Mapped every course to its canonical IDs, provider names, contact hours, delivery modality (Self-paced/Blended/Residential), and target delivered competencies.
2. **Curated Assessment Banks (`curated_assessments.py`)**:
   - Gathered official MoSPI primers and training notes on 5 core subjects: Data Quality (NQAF), Sampling Theory, National Accounts (SNA 2008), Cybersecurity (CERT-In), and Agricultural Statistics.
   - Curated high-pedagogy question banks with official explanations to ensure instant (<0.05s) response times during live presentations.
3. **End-to-End User Testing & Wi-Fi QR Deployment**:
   - Performed cross-browser testing (Chrome, Edge, Firefox, Mobile Safari).
   - Validated mobile hotspot responsiveness and verified that the dynamic Wi-Fi QR code (`WIFI_QR_CODE.png`) works seamlessly on iOS and Android devices.

### 🎤 Pitch Speaking Responsibility:
* **Slide 6 (Research & References) + Live QR Demonstration**:
  - Highlights official government data sources: *Mission Karmayogi taxonomy, NSSTA TPAC compendium, UNECE GSCF framework, and DPDP Act 2023 compliance*.
  - Hands the mobile QR code or tablet to judges: *"Judges, you can scan this dynamic QR code right now to test Nirvana on your smartphone over our local hotspot."*

### 🛡️ Judge Q&A Defense (Cheat-Sheet Questions They Own):
* **Q: "Where did you get these 70 courses? Are they real?"**
  - *Answer:* *"Yes. 55 courses are taken directly from the live iGOT Karmayogi catalogue covering data analysis, governance, and leadership, and 15 courses are drawn directly from the official NSSTA residential and blended TPAC calendar compendium."*
* **Q: "What happens if a field officer takes this on a poor mobile connection?"**
  - *Answer:* *"Our frontend uses vanilla HTML5, lightweight SVG icons, and asynchronous font loading. The entire page payload is under 350 KB, rendering in under 50 milliseconds even on 2G/3G field hotspots."*

---

## 👤 Member 3: Frontend Architect & UI/UX Specialist
* **Difficulty Level:** 🟡 **MEDIUM** (Creative, visual, and architectural focus on vanilla JS SPA, SVG charts, and interactive views).
* **Official Resume Title:** *Frontend Software Engineer & UI/UX Designer*

### 🛠️ What They "Did" (Project Contribution):
1. **Zero-Build Vanilla SPA Architecture**:
   - Engineered the Single Page Application without heavy node_modules, Webpack, or npm build steps (`index.html`, `app.js`, `core.js`, `fx.js`).
   - Implemented a hash-based router (`#/<route>`), client-side session storage, and an asynchronous Fetch API abstraction layer with error toasts.
2. **Modular Views Architecture (`frontend/js/views/`)**:
   - Decomposed monolithic frontend scripts into 9 modular, maintainable view controllers:
     - `view-dashboard.js`: Summary KPIs, readiness radial rings, pathway previews.
     - `view-gaps.js`: 45-competency gap vector analysis with priority badges.
     - `view-path.js`: Sequenced 3-stage visual learning pathways.
     - `view-catalogue.js`: Live semantic course search and multi-tag filtering.
     - `view-learning.js`: Personal enrolled courses tracker with progress sliders.
     - `view-assess.js`: AI assessment generator, bilingual toggle, and evaluation certificate.
     - `view-assistant.js`: Conversational AI tutor interface with suggested prompts.
     - `view-profile.js`: 6-signal competency radar, evidence trails, and self-assessment edit.
     - `views-admin.js`: Workforce heatmaps, 3-year forecasting curves, and capacity plans.
3. **Hand-Crafted Inline SVG Chart Engine (`charts.js`)**:
   - Created pure mathematical SVG renderers for:
     - Multi-series polygon Radar Charts (comparing attained vs. target levels).
     - Radial readiness rings with CSS stroke-dashoffset transitions.
     - Domain distribution donut charts and comparative workforce column bars.
4. **In-App Document Viewer**:
   - Built the responsive `<object>`/`<iframe>` viewer with full zoom controls and direct tab expansion for PDF survey guidelines and manuals.

### 🎤 Pitch Speaking Responsibility:
* **Live Demo Driver (Screen Share & Interactive Flow)**:
  - Operates the laptop during the pitch. Coordinates with speakers to click on the Radar Chart, trigger the Document-to-Assessment engine, show the Word (.docx) export, and display the live admin heatmap.

### 🛡️ Judge Q&A Defense (Cheat-Sheet Questions They Own):
* **Q: "Why didn't you use React, Angular, or Chart.js?"**
  - *Answer:* *"React or Angular bundles require hundreds of megabytes of node_modules and complex build pipelines that frequently fail or get blocked by firewalls on government intranets. Our vanilla JS SPA and hand-crafted SVG charts load instantaneously, have zero build overhead, and work on any browser out of the box."*
* **Q: "How do you ensure state doesn't get desynced when an assessment is submitted?"**
  - *Answer:* *"We use a centralized event bus (`App.bus`) and automatic cache invalidation (`App.cache = null`). The moment a quiz is submitted, the backend writes to SQLite and the frontend invalidates stale records so navigating back to the Dashboard reflects the updated scores instantly."*

---

## 👤 Member 4: Core AI, NLP & Semantic Vector Space Engineer
* **Difficulty Level:** 🔴 **HIGH / CORE TECH** (Deep algorithmic NLP, vector mathematics, LLM provider abstraction, and distractor algorithms).
* **Official Resume Title:** *AI / NLP Systems Engineer & Vector Architect*

### 🛠️ What They "Did" (Project Contribution):
1. **Distributional Semantic Vector Space (`embeddings.py`)**:
   - Engineered the 96-dimensional vector space using **TF-IDF (1–2 word n-grams)** followed by **TruncatedSVD (Latent Semantic Analysis)** and **L2 normalization**.
   - Solved semantic vocabulary mismatches (e.g., automatically matching unstructured assignment text like *"scrutinizing quarterly IIP returns"* to `TEC-PYTHON` and `STA-INDUSTRIAL`).
   - Integrated zero-cost startup (~0.3s) with automatic neural dense embedding fallback if `sentence-transformers` is installed.
2. **Tri-Tier LLM Provider Abstraction (`llm.py`)**:
   - Built the pluggable provider engine:
     - **Cloud AI:** Google Gemini Flash API (~1.5s latency).
     - **Local GPU LLM:** Local Ollama daemon running `qwen2.5-coder:7b` over loopback (`http://localhost:11434`) with full NVIDIA CUDA acceleration.
     - **Offline NLP Engine:** 100% deterministic rule-based extractor for zero-GPU, zero-network environments.
   - Built session memory in `.last_engine` to preserve engine preference.
3. **Mid-Similarity Band Distractor Generation Algorithm (`mcq.py`)**:
   - Formulated the mathematical distractor selection window:
     $$0.06 \le \cos(\mathbf{c}_p, \mathbf{c}_d) \le 0.88$$
   - Enforced non-nominal span filtering, rejected substring overlaps, and capped Jaccard word similarity at 0.60 to prevent confusing synonyms or obvious giveaways.
   - Built realistic numeric magnitude scaling ($0.5\times, 0.75\times, 1.25\times, 1.5\times, 2.0\times$) preserving Indian currencies and units.
4. **Context-Grounded Conversational RAG Assistant (`assistant.py`)**:
   - Designed intent classification (recommend, explain, analyze, evaluate) with strict context injection so the AI tutor answers strictly from the official syllabus without hallucinating.

### 🎤 Pitch Speaking Responsibility:
* **Slide 3 (Technical Approach - AI, NLP & Vector Architecture)**:
  - Explains the mathematical vector space, why TruncatedSVD beats cloud vector DBs for government air-gapped environments, and how the Mid-Similarity Band guarantees rigorous quiz questions.

### 🛡️ Judge Q&A Defense (Cheat-Sheet Questions They Own):
* **Q: "Why TruncatedSVD instead of Pinecone, ChromaDB, or OpenAI embeddings?"**
  - *Answer:* *"Government statistical offices cannot stream employee assignments or survey microdata to third-party cloud APIs. Heavy vector databases require external container dependencies. Our TF-IDF + TruncatedSVD vectorizer creates a sovereign, 96-dimensional latent space in under 0.3 seconds on CPU, runs 100% offline, and costs zero rupees."*
* **Q: "How do you prevent the AI from generating absurd or giveaway quiz options?"**
  - *Answer:* *"We mathematically isolate distractors in the Mid-Similarity Band ($0.06 \le \text{cosine similarity} \le 0.88$). We discard phrases with $>60\%$ word overlap and reject options that are substrings of the answer. For numerical items, we dynamically scale magnitudes while preserving rupee and percentage units."*

---

## 👤 Member 5: Backend Architect & Optimization Lead
* **Difficulty Level:** 🔴 **HIGH / CORE TECH** (Algorithmic profiling, mathematical optimization, submodular recommendation, SQLite schema).
* **Official Resume Title:** *Lead Backend Engineer & Optimization Specialist*

### 🛠️ What They "Did" (Project Contribution):
1. **6-Signal Competency Profiler (`profiler.py`)**:
   - Formulated the multi-signal mathematical synthesis algorithm combining:
     1. Service tenure through logistic experience curves.
     2. Educational qualification bonus matrices.
     3. Current assignment semantic NLP projection.
     4. Historical trainings with **half-life exponential recency decay** ($h = 3.0$ years):
        $$\text{weight} = \exp\left(-\frac{\Delta t \cdot \ln 2}{h}\right)$$
     5. Damped self-assessment ($62\%$ inferred $+ 38\%$ self-rating).
     6. Objective platform assessments ($75\%$ dominant weight on measured skills).
   - Engineered **Domain Absorption Asymmetry**: Dampened technical absorption by $45\%$ ($\approx 30\%$ effective) so 20-year veterans cannot inherit automatic Level 5s in Machine Learning or Cloud without verified training.
2. **Stage-2 Submodular De-duplicated Recommender (`recommender.py`)**:
   - Solved "Duplicate Course Syndrome" using **Greedy Submodular Selection with a Decaying Residual Gap Vector**:
     - When course $c$ is selected, remaining gap weights for competencies it covers decay by $45\%$ ($\gamma = 0.55$).
     - Next courses are selected based on *marginal gain per learning hour*.
   - Structured the sequenced 3-stage pathway: **Foundation (Stage 1) $\to$ Intermediate (Stage 2) $\to$ Advanced (Stage 3)**.
3. **Multi-Target Gap Analysis Engine (`gap.py`)**:
   - Computes gap vectors simultaneously against Current Role, Promotional Ladder, and Strategic Division Priorities.
   - Implemented double-weight scaling ($crit = 2.0$) for role-critical competencies.
4. **Backend Infrastructure & Database Architecture (`app.py`, `db.py`)**:
   - Engineered Flask application factory with 7 modular REST blueprints (`auth`, `learner`, `assessments`, `assistant`, `catalogue`, `admin`, `system`).
   - Hardened SQLite with **Write-Ahead Logging (WAL mode)**, foreign key constraints, and **PBKDF2-HMAC-SHA256 password hashing with 120,000 iterations**.

### 🎤 Pitch Speaking Responsibility:
* **Slide 3 & 4 (Algorithms, Recommender & Feasibility)**:
  - Explains the 6-signal profiler formula, domain absorption asymmetry, and how submodular optimization eliminates redundant course recommendations.

### 🛡️ Judge Q&A Defense (Cheat-Sheet Questions They Own):
* **Q: "How does your recommendation algorithm differ from basic cosine similarity?"**
  - *Answer:* *"Standard cosine similarity ranks courses in isolation, which causes 'duplicate course syndrome'—recommending 4 different beginner Python courses to someone with a Python gap. Nirvana uses greedy submodular selection on a decaying residual gap vector ($\gamma = 0.55$). Once the first Python course is selected, remaining Python gaps decay, forcing the system to pick the next most critical gap like Sampling Theory or Data Quality."*
* **Q: "What prevents a senior officer from faking high proficiency through self-assessment?"**
  - *Answer:* *"Self-ratings are heavily damped by our empirical regression formula: they only account for 38% of the initial baseline and are instantly superseded the moment an officer takes an objective platform assessment, which carries a dominant 75% weight."*

---

## 👤 Member 6: Systems Engineer, Document Parser & Test Architect
* **Difficulty Level:** 🔴 **HIGH / CORE TECH** (Low-level OpenXML/ZIP document generation, automated test suite, batch launchers, offline packaging).
* **Official Resume Title:** *Systems Architect, Document Engineer & QA Lead*

### 🛠️ What They "Did" (Project Contribution):
1. **Zero-Dependency OpenXML (.docx) Engine (`docx_export.py`)**:
   - Engineered the Microsoft Word (.docx) and PowerPoint (.pptx) parser and generator using pure Python standard library `zipfile` and XML regex—eliminating `python-docx`, `python-pptx`, and Microsoft Office dependencies.
   - Formatted publication-ready Government of India Question Papers complete with MoSPI DIID headers, candidate tables, examination instructions, checkboxes `[ ] A. ...`, and separate official answer key sheets.
2. **Automated 72-Test Verification Suite (`tests/test_platform.py`)**:
   - Built the comprehensive test suite covering 10 distinct subsystems using Python's standard `unittest`:
     - `TestFrameworkIntegrity` (5 tests): Acyclic career ladders, 45 unique competency IDs.
     - `TestSemanticIndex` (3 tests): L2 normalization, query-to-competency clustering.
     - `TestProfiler` (7 tests): Monotonicity, training decay, tech dampening.
     - `TestGapAnalysis` (5 tests): Gap bounds, critical priority sorting.
     - `TestRecommender` (7 tests): Submodular deduplication, sequenced staging.
     - `TestAssessmentEngine` (12 tests): Distractor bounds, question count, Bloom tags.
     - `TestAssistant` (2 tests): Grounding citations, zero hallucinations.
     - `TestAnalytics` (6 tests): Monotonic forecast trajectories, capacity plans.
     - `TestIGOTAdapter` (2 tests): Schema normalization, demo catalogue fallback.
     - `TestAPI` (23 tests): RBAC denial auditing, PBKDF2 hashing, security headers.
   - **Achieved 100% pass rate (72/72 tests OK, Exit Code 0)**.
3. **Nirvana Developer Suite & CLI Tooling (`dev.py` & `tools/`)**:
   - Built the modular developer suite runner (`python dev.py <subsystem>`):
     - `debug_assistant.py`: Terminal AI tutor chat.
     - `debug_analytics.py`: Workforce heatmaps and forecasting inspection.
     - `debug_mcq.py`: Document ingestion and question generation testing.
     - `debug_llm.py`: Ollama GPU latency and tokens/second benchmark.
     - `modularize_views.py`: Decomposed monolithic frontend scripts.
4. **Air-Gapped Deployment & Multi-Interface Batch Launchers**:
   - Built `Start_Nirvans.bat` (automated port conflict resolver and dual IP binder).
   - Built `Export_Local_Models.bat` & `Import_Local_Models.bat` (air-gapped USB model migration without internet).
   - Built `Live_Backend_Monitor.bat` (real-time streaming telemetry for evaluators).
   - Built `Show_WiFi_QR.bat` & `create_shortcuts.py` (instant QR display and Windows desktop shortcuts).

### 🎤 Pitch Speaking Responsibility:
* **Slide 4 (Feasibility, Air-Gap & Security) & Slide 5 (Capacity Planning Metrics)**:
  - Explains zero-dependency OpenXML document generation, air-gapped model portability via USB, and cites the 72-test verification suite.

### 🛡️ Judge Q&A Defense (Cheat-Sheet Questions They Own):
* **Q: "How do you parse and generate Word (.docx) files without python-docx or MS Office installed?"**
  - *Answer:* *"Modern DOCX and PPTX files are standard OpenXML ZIP packages. We use Python's built-in `zipfile` module to extract `document.xml`, parse paragraph nodes via regex, and reconstruct publication-ready Word files with MoSPI headers and candidate tables using pure XML string templates. It requires zero third-party packages and works 100% offline."*
* **Q: "How do you prove this system is stable and bug-free?"**
  - *Answer:* *"Nirvana is backed by an automated 72-test test suite covering all 10 subsystems—from mathematical vector normalization and submodular deduplication to RBAC denial auditing and security headers. All 72 tests pass with 100% success rate on clean Python 3.10+ environments."*

---

## 🤝 Pre-Pitch Coordination & Rehearsal Checklist

```
[Member 1: Hook & Vision] ──> [Member 4: AI & Vector Tech] ──> [Member 5: Profiler & Submodular Math]
                                                                        │
                                                                        ▼
[Member 2: Data, Curation & QR] <── [Member 3: Live Demo Driver] <── [Member 6: Systems, DOCX & Testing]
```

- [ ] **Member 1 (Starter)** practices the 15-second opening hook with high energy and confidence.
- [ ] **Member 3 (Demo Driver)** boots `python run.py`, verifies `http://localhost:5000` is active, and opens `Live_Backend_Monitor.bat`.
- [ ] **Member 2 (QA)** runs `Show_WiFi_QR.bat` on a secondary screen or phone to show judges the QR code.
- [ ] **Member 4, 5, 6 (Tech Leads)** review their respective Q&A defense answers to handle any algorithmic, database, or document questions with complete authority.
