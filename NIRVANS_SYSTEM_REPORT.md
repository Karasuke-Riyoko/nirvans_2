# Nirvana: Comprehensive Technical & System Architecture Report

> **AI-Enabled Skill Intelligence & Learning Platform for India's Official Statistical System**  
> **Prepared by:** Team Nirvans · Smart India Hackathon 2026 (MoSPI DIID)  
> **Repository / Codebase:** Nirvana (`nirvans`)

---

## Table of Contents
1. [Executive Summary & Purpose](#1-executive-summary--purpose)
2. [Key Differentiators & Design Philosophy](#2-key-differentiators--design-philosophy)
3. [System Architecture & Directory Structure](#3-system-architecture--directory-structure)
4. [Data Layer & Domain Frameworks](#4-data-layer--domain-frameworks)
   - 4.1. The 45-Competency Framework & 0–5 Proficiency Scale
   - 4.2. Job Roles, Career Ladders & Criticality
   - 4.3. Unified Learning Catalogue (iGOT Karmayogi + NSSTA TPAC)
   - 4.4. Curated Assessment Question Banks (`curated_assessments.py`)
   - 4.5. SQLite Database Schema & Persistence
5. [The AI Core Engines: Algorithmic & Mathematical Specifications](#5-the-ai-core-engines-algorithmic--mathematical-specifications)
   - 5.1. Distributional Semantic Vector Space (`embeddings.py`)
   - 5.2. 6-Signal Competency Profiler & Evidence Trail (`profiler.py`)
   - 5.3. Prioritised Skill-Gap Analysis Engine (`gap.py`)
   - 5.4. Two-Stage Learning Pathway Recommender (`recommender.py`)
   - 5.5. AI Intelligent Assessment Engine (`mcq.py`)
   - 5.6. Grounded Virtual Assistant (`assistant.py`)
   - 5.7. Predictive Workforce Intelligence & Capacity Planning (`analytics.py`)
   - 5.8. Pluggable LLM Provider Abstraction (`llm.py`)
6. [iGOT Karmayogi Integration Architecture (`igot.py`)](#6-igot-karmayogi-integration-architecture-igotpy)
7. [Security, Access Control & Governance](#7-security-access-control--governance)
8. [Complete REST API Reference](#8-complete-rest-api-reference)
9. [Frontend Architecture & UI/UX Design System](#9-frontend-architecture--uiux-design-system)
10. [Execution, Configuration & Testing Suite](#10-execution-configuration--testing-suite)
11. [Anticipated Questions & Evaluator FAQ (Cheat Sheet for Claude)](#11-anticipated-questions--evaluator-faq-cheat-sheet-for-claude)

---

## 1. Executive Summary & Purpose

**Nirvana** (engineered by **Team Nirvans**) is an enterprise-grade AI skill intelligence, competency assessment, and personalized learning platform engineered specifically for the **Official Statistical System of India**, covering the **Ministry of Statistics and Programme Implementation (MoSPI)**, the **National Statistical Office (NSO)**, the **National Sample Survey Training Academy (NSSTA)**, and **State Directorates of Economics & Statistics (DES)**.

### Core Objectives:
1. **Automated Competency Profiling**: Ingests existing administrative records (designation, tenure, qualification, current assignment, previous trainings) and platform assessments to build explainable 0–5 proficiency profiles across 45 statistical, technical, digital governance, and managerial competencies.
2. **Dynamic Skill-Gap Analysis**: Computes multi-target gap vectors comparing current competency levels against current job roles, next-level promotional roles, and divisional strategic priorities.
3. **Personalised, De-duplicated Learning Pathways**: Curates sequenced pathways from 70 programmes (55 iGOT Karmayogi modules + 15 NSSTA TPAC calendar programmes) using submodular marginal-utility selection to prevent redundant recommendations.
4. **Intelligent Assessment Engine**: Automatically ingests official documents (`.docx`, `.pptx`, `.pdf`, `.txt`, `.md`, `.csv`, `.html`) and generates objective multiple-choice quizzes with plausible distractors, Bloom taxonomy levels, and instant explanations. Submissions feed measured competency scores back into the official's profile (closed-loop learning).
5. **Predictive Workforce Analytics**: Empowers administrators with inspectable 3-year supply-and-demand forecasting, divisional competency heatmaps, training effectiveness metrics, and an actionable capacity-building commissioning plan.

---

## 2. Key Differentiators & Design Philosophy

| Architectural Decision | Traditional Approach | Nirvana Implementation | Rationale |
|---|---|---|---|
| **Runtime Dependencies** | Heavy frameworks, Node/npm, GPU containers, external vector DBs | **Only 3 packages:** `Flask`, `scikit-learn`, `numpy` | Runs cleanly on air-gapped government servers with zero setup and zero external network calls. |
| **Semantic Engine** | Hosted vector DBs + cloud embedding APIs | **TF-IDF (1–2 grams) $\to$ TruncatedSVD $\to$ L2 Normalisation** (with automatic transformer fallback) | Instant execution (~0.3s startup), zero per-query API cost, 100% offline reliability. |
| **Recommendation Strategy** | Naive cosine similarity ranking | **Two-Stage:** Hybrid scoring + **Greedy submodular selection on a decaying residual gap vector** | Eliminates duplicate course syndrome (e.g., recommending 4 Python courses to one user). |
| **Document Parsing** | Heavy libraries (`python-docx`, `python-pptx`, OCR engines) | **Python Standard Library `zipfile` + XML regex/tag-stripping** | DOCX and PPTX are parsed without third-party dependencies. |
| **LLM Dependency** | System breaks if API key expires or network drops | **Dual-Engine Architecture**: Local deterministic NLP pipeline with optional hosted LLM overlay | Guaranteed offline operation; bad LLM outputs are discarded and topped up locally. |
| **Frontend Stack** | Complex SPA frameworks (React/Vue/Angular) requiring build tools | **Vanilla HTML5, semantic CSS variables, Vanilla JS SPA** | Zero build step, instant load times, inspectable inline SVG charts without external charting libraries. |
| **Tenure Modeling** | Seniority assumed to equal universal proficiency | **Domain-differentiated absorption factors** (100% statistical, 45% emerging tech) | Exposes honest AI/cloud/data-engineering gaps in senior officers rather than papering over them. |

---

## 3. System Architecture & Directory Structure

```
nirvans_2/
├── Setup_Nirvans.bat          # Interactive preflight & automated virtualenv/dependency installer
├── Start_Nirvans.bat          # Clean runner launching Python upfront engine selector and dual Wi-Fi/localhost server
├── Start_Nirvana.lnk          # Quick desktop/folder shortcut for 1-click startup
├── Live_Backend_Monitor.bat   # Real-time streaming console monitor for judges/evaluators without IDE
├── Live_Backend_Monitor.lnk   # Quick shortcut for launching real-time live telemetry
├── Show_WiFi_QR.bat           # Instant standalone QR code display for mobile evaluators
├── Show_WiFi_QR.lnk           # Quick shortcut for Wi-Fi QR code display
├── WIFI_QR_CODE.png           # Auto-generated QR code for instant mobile Wi-Fi connection
├── Export_Local_Models.bat    # Air-gapped model exporter: saves Ollama models to USB for zero-internet PC migration
├── Import_Local_Models.bat    # Air-gapped model importer: restores Ollama models from USB on destination PC
├── HOW_TO_TRANSFER_TO_ANOTHER_PC.md # Complete step-by-step air-gapped system transfer guide
├── NIRVANS_SYSTEM_REPORT.md   # Comprehensive technical & system architecture report
├── SIH_2026_PRESENTATION_KIT/ # Comprehensive hackathon dossiers, jury briefs, presenter guides & slide decks
│   ├── SIH2026_Nirvans_Official_Submission.pptx # Primary official presentation deck
│   ├── SIH2026_Nirvana_Official_Submission.pptx # Submission deck copy
│   ├── TEAM_MASTER_DOSSIER_ALL_IN_ONE.md       # Comprehensive 1-stop jury dossier & deep-dive technical brief
│   ├── SIH2026_Nirvans_Presenter_Brief.md       # Presenter talking points, pitch cue cards & timing guide
│   └── SIH2026_Presenter_Strategy_And_Competitor_Analysis.md # Competitive differentiation matrix & strategy
└── nirvans/
    ├── run.py                 # CLI & launcher: 3-tier engine prompt, .last_engine persistence, auto-browser, Wi-Fi QR
    ├── dev.py                 # Nirvana Developer Suite: isolated runner for Assistant, MCQ, Profiler, LLM, Tests
    ├── create_shortcuts.py    # Automated Windows shortcut (.lnk) builder with embedded icons
    ├── requirements.txt       # Core runtime dependencies: Flask, scikit-learn, numpy
    ├── README.md              # High-level overview and quickstart guide
    ├── NIRVANS_SYSTEM_REPORT.md # Comprehensive system architecture and AI reference report
    ├── samples/
    │   └── sampling_primer.md # Demonstration document for the assessment engine
    ├── tools/
    │   ├── debug_assistant.py # CLI diagnostic tool for virtual assistant retrieval and grounding
    │   ├── debug_analytics.py # CLI diagnostic tool for workforce analytics, heatmaps and forecasting
    │   ├── debug_mcq.py       # CLI diagnostic tool for testing document ingestion and question generation
    │   ├── debug_llm.py       # CLI diagnostic tool for benchmarking Ollama GPU latency and tokens/second
    │   └── modularize_views.py # Developer utility partitioning learner views into modular components
    ├── tests/
    │   └── test_platform.py   # Comprehensive 72-test suite using Python's stdlib unittest (100% pass, OK)
    ├── backend/
    │   ├── app.py             # Flask application factory, CORS, static hosting, Blueprint registration
    │   ├── db.py              # SQLite schema, PBKDF2 password hashing, query abstraction, audit logging
    │   ├── igot.py            # iGOT Karmayogi API adapter (demo / live modes, normalisation)
    │   ├── routes/            # Modular REST API Blueprints:
    │   │   ├── __init__.py    # Centralized blueprint registration
    │   │   ├── common.py      # Auth decorators, shared helpers, rate limits, caching
    │   │   ├── auth.py        # Login, logout, session management, user profile DTO
    │   │   ├── learner.py     # Competency profile, skill gaps, learning pathways, enrolments, progress
    │   │   ├── assessments.py # Document upload, MCQ generation, grading, submission, history, DOCX export
    │   │   ├── assistant.py   # Grounded conversational AI tutor endpoint & suggestion prompts
    │   │   ├── catalogue.py   # Course search, filtering, detail retrieval
    │   │   ├── admin.py       # Workforce overview, competency map, 3-yr forecast, capacity plan, audit
    │   │   └── system.py      # Health status, framework schema, engine telemetry
    │   ├── data/
    │   │   ├── competencies.py# 45-competency framework across 4 domains, 0–5 proficiency scale
    │   │   ├── roles.py       # 14 roles, baseline & overridden targets, career ladders, division priorities
    │   │   ├── courses.py     # 70 courses: 55 iGOT Karmayogi + 15 NSSTA TPAC calendar programmes
    │   │   ├── curated_assessments.py # Pre-baked question banks for instant (<0.05s) pitch demo responses
    │   │   └── seed.py        # Deterministic synthetic workforce generator (72 officials)
    │   └── ai/
    │       ├── embeddings.py  # Shared TF-IDF -> TruncatedSVD distributional semantic vector space
    │       ├── profiler.py    # 6-signal competency inference with confidence scores & evidence trails
    │       ├── gap.py         # Role & promotion readiness, priority-weighted gap analysis
    │       ├── recommender.py # Hybrid scoring + submodular marginal-gain pathway sequencer
    │       ├── mcq.py         # Assessment engine: document parsing -> NLP extraction -> generation -> grading
    │       ├── docx_export.py # Zero-dependency OpenXML (.docx) question paper & answer key generator
    │       ├── assistant.py   # Context-grounded RAG virtual assistant (intent classifier + NLG)
    │       ├── analytics.py   # Predictive workforce intelligence, demand-supply forecast, capacity plan
    │       └── llm.py         # Provider abstraction: Local Ollama (GPU) / OpenAI / Anthropic / Gemini / NLP
    └── frontend/
        ├── index.html         # Single Page Application shell entrypoint
        ├── css/
        │   └── app.css        # Dark design system tokens, surface hierarchy, high-contrast controls, micro-interactions
        └── js/
            ├── app.js         # Client-side router, authentication state, navigation shell
            ├── core.js        # Global action bus, Fetch API wrapper, formatting helpers, toast notifications
            ├── fx.js          # Progressive enhancement: cursor trail, magnetic buttons, card spotlight
            ├── charts.js      # Hand-crafted inline SVG charts (radar, donut, column, horizontal bar, ring)
            ├── views-admin.js # Admin views: Workforce Overview, Competency Map, Forecast, Capacity Plan, Register, Audit
            ├── views-learner.js # Monolithic learner views backup
            └── views/         # Modular Learner Views:
                ├── common.js         # Shared learner widgets, course cards, details modal
                ├── view-dashboard.js # Summary KPIs, readiness rings, active learning pathway preview
                ├── view-gaps.js      # Role & promotion gap vector analysis, priority badges
                ├── view-path.js      # Sequenced 3-stage learning pathway with submodular deduplication
                ├── view-catalogue.js # Unified course search & filter (iGOT + NSSTA)
                ├── view-learning.js  # My enrolled courses, progress tracking, simulation
                ├── view-assess.js    # AI Assessment generator, bilingual quiz, official evaluation certificate
                ├── view-assistant.js # Grounded RAG conversational learning assistant
                └── view-profile.js   # 6-signal competency radar, evidence trails, self-assessment edit
```

---

## 4. Data Layer & Domain Frameworks

### 4.1. The 45-Competency Framework & 0–5 Proficiency Scale
Modelled on the **National Competency Framework for Official Statistics (NCF-OS)** and the **UN Generic Statistician Competency Framework (GSCF)**, mapped to the iGOT Karmayogi taxonomy across 4 distinct domains:

1. **Statistical Competencies (13 Competencies - Domain Accent: `#4F8CFF`)**:
   - `STA-SURVEY-DESIGN`: Survey Design & Questionnaire Development
   - `STA-SAMPLING`: Sampling Theory & Estimation (Complex designs, PPS, weights, variance)
   - `STA-NATIONAL-ACCOUNTS`: National Accounts Statistics (SNA 2008, GDP/GVA, SUT)
   - `STA-PRICE`: Price Statistics & Index Numbers (CPI, WPI, IIP deflators)
   - `STA-LABOUR`: Labour & Employment Statistics (PLFS, ICLS standards)
   - `STA-AGRI`: Agricultural Statistics (Crop area/yield estimation, GCES, CCE, remote sensing)
   - `STA-INDUSTRIAL`: Industrial Statistics (ASI, IIP, business registers, NIC, MSME)
   - `STA-SDG`: SDG Indicator Framework (National Indicator Framework, disaggregation)
   - `STA-METADATA`: Metadata & Statistical Standards (SDMX, DDI, GSBPM, GSIM, classifications)
   - `STA-DATA-QUALITY`: Data Quality Assurance Frameworks (NQAF, editing, imputation, error profiling)
   - `STA-CENSUS`: Census & Large-Scale Operations (Enumeration blocks, CAPI deployment)
   - `STA-TIMESERIES`: Time Series & Forecasting (ARIMA/SARIMA, seasonal adjustment, X-13)
   - `STA-DISSEMINATION`: Statistical Dissemination & Data Storytelling (Microdata, anonymisation)

2. **Technical Competencies (14 Competencies - Domain Accent: `#22D3EE`)**:
   - `TEC-PYTHON`: Python for Data Analysis
   - `TEC-R`: R Statistical Computing
   - `TEC-SQL`: Relational Databases & SQL
   - `TEC-STATA`: Stata for Econometrics & Survey Analysis
   - `TEC-SPSS`: SPSS Statistical Package
   - `TEC-SAS`: SAS Enterprise Analytics
   - `TEC-GIS`: Geographic Information Systems & Spatial Analysis
   - `TEC-VIZ`: Data Visualisation & Dashboard Design
   - `TEC-ML`: Machine Learning for Official Statistics *(Emerging)*
   - `TEC-CLOUD`: Cloud Computing for Statistical Systems *(Emerging)*
   - `TEC-API`: API Integration & Automated Data Pipelines
   - `TEC-OPENDATA`: Open Data Standards & Machine-Readable Dissemination
   - `TEC-BIGDATA`: Big Data Technologies & Distributed Computing
   - `TEC-DATAENG`: Data Pipeline Engineering & ETL Architecture

3. **Digital Governance Competencies (8 Competencies - Domain Accent: `#FBBF24`)**:
   - `GOV-CYBER`: Information Security & Critical Data Protection
   - `GOV-PRIVACY`: Data Privacy, Confidentiality & DPDP Act Compliance
   - `GOV-ESIGN`: Digital Signatures & e-Office Workflows
   - `GOV-GOVCLOUD`: Government Cloud Adoption & MeghRaj Framework
   - `GOV-DPI`: Digital Public Infrastructure & Government Stacks
   - `GOV-EGOV`: e-Governance Standards & Service Delivery Guidelines
   - `GOV-RECORDS`: Public Records Management & Archival Procedures
   - `GOV-PROCURE`: Public Procurement for Digital Projects (GeM, GFR)

4. **Behavioural & Managerial Competencies (10 Competencies - Domain Accent: `#8B5CF6`)**:
   - `BEH-LEADERSHIP`: Leadership & Strategic Thinking
   - `BEH-COMMUNICATION`: Clear & Persuasive Communication
   - `BEH-PROJECT`: Project Planning & Execution
   - `BEH-ETHICS`: Public Service Ethics & Integrity
   - `BEH-DECISION`: Evidence-Based Decision Making
   - `BEH-CHANGE`: Change Management & Technology Adoption
   - `BEH-STAKEHOLDER`: Stakeholder & Inter-Agency Coordination
   - `BEH-TEAM`: Team Collaboration & Cross-Functional Working
   - `BEH-TRAINING`: Training, Mentoring & Instructional Design
   - `BEH-PROBLEM`: Structured Problem Solving & Analytical Innovation

#### The 0–5 Proficiency Scale:
- **Level 0 (None)**: No exposure to the competency.
- **Level 1 (Awareness)**: Understands core concepts and terminology.
- **Level 2 (Working)**: Performs routine tasks under direct supervision.
- **Level 3 (Practitioner)**: Operates independently on standard problems; resolves common exceptions.
- **Level 4 (Advanced)**: Designs solutions, resolves non-standard edge cases, audits others.
- **Level 5 (Expert)**: National authority, authors frameworks, trains across cadres, represents India internationally.

---

### 4.2. Job Roles, Career Ladders & Criticality
The platform configures **14 Job Roles** spanning the statistical hierarchy:
- Field Operations: `ROLE-FI` (Field Investigator)
- Data Processing: `ROLE-DPA` (Data Processing Assistant)
- Statistical Cadre (Junior to Apex): `ROLE-JSO` (Junior Statistical Officer), `ROLE-SI` (Statistical Investigator Gr. II), `ROLE-SSO` (Senior Statistical Officer), `ROLE-AD` (Assistant Director), `ROLE-DD` (Deputy Director), `ROLE-DIR` (Director), `ROLE-DDG` (Deputy Director General)
- Specialized Cadres: `ROLE-ECON` (Senior Economist/Analyst), `ROLE-DATASCI` (Data Scientist), `ROLE-IT` (Senior IT / Systems Officer), `ROLE-TRAINER` (Faculty / Training Officer at NSSTA), `ROLE-STATE` (State Directorate Officer)

**Target Profile Expansion Mechanism**:
Each role definition specifies a baseline expected proficiency across the 4 domains (e.g., `ROLE-SSO` baseline: Statistical=3, Technical=3, Governance=2, Behavioural=3) plus specific target overrides for domain-specific competencies (e.g., `STA-SAMPLING: 4`, `STA-DATA-QUALITY: 4`, `TEC-PYTHON: 3`).  
Every role designates **Role-Critical Competencies** (e.g., for `ROLE-SSO`: `STA-SAMPLING`, `STA-SURVEY-DESIGN`, `STA-DATA-QUALITY`, `TEC-PYTHON`). Critical competencies carry **double weight ($crit = 2.0$)** in gap calculation, prioritization, and readiness scoring.

---

### 4.3. Unified Learning Catalogue
The learning database incorporates **70 programmes**:
- **55 iGOT Karmayogi Modules (`igot`)**: Multi-lingual, self-paced and blended courses covering official statistics, modern programming (Python/R), database engineering, data governance, cybersecurity, and managerial leadership.
- **15 NSSTA TPAC Calendar Programmes (`nssta_tpac`)**: Specialized, residential, blended, and executive training curricula formally endorsed by the **Training Policy and Advisory Committee (TPAC)** of the National Sample Survey Training Academy.

Every course record specifies: canonical ID, title, provider, source, proficiency level (Foundation, Intermediate, Advanced), duration in contact hours, narrative description, mapping of delivered competency levels (`{competency_id: delivered_level}`), supported languages, delivery modality, average user rating, and course URL.

---

### 4.4. Curated Assessment Question Banks (`curated_assessments.py`)
To guarantee instantaneous, ultra-reliable live demonstrations during Smart India Hackathon jury evaluations without relying on external network conditions or GPU warm-up delays, Nirvana provides pre-baked curated assessment banks (`CURATED_BANKS` in `backend/data/curated_assessments.py`):
- **5 Official Training Note Modules**:
  1. `data-quality`: Data Quality Assurance in Official Statistics (NQAF dimensions, punctuality vs. timeliness, Winsorisation, item non-response imputation).
  2. `sampling-theory`: Probability Sampling & Survey Estimation (SRS vs. PPS, design effect, post-stratification, Horvitz-Thompson estimator).
  3. `national-accounts`: System of National Accounts & Macroeconomic Aggregates (SNA 2008, GVA at basic prices, FISIM, double deflation).
  4. `cybersecurity`: Information Security & Digital Governance in MoSPI (Data classification, CERT-In guidelines, zero trust, differential privacy).
  5. `agri-stats`: Agricultural Statistics & Crop Yield Forecasting (General Crop Estimation Surveys, CCE, remote sensing integration, FASAL).
- **Instant Response Mechanism**: When the user selects or pastes one of these standard notes, `mcq.py:match_curated_note` detects key signature phrases and returns curated, pedagogically refined questions with complete rationales in `<0.05 seconds`.
- **Live Generative Pipeline for Custom Content**: Whenever an official uploads a custom `.docx`, `.pptx`, `.pdf`, `.txt` or enters custom text, the system automatically runs the full generative pipeline (Ollama GPU / Gemini Cloud / Local NLP fallback).

---

### 4.5. SQLite Database Schema & Persistence
Data is persisted in SQLite with **Write-Ahead Logging (WAL)** enabled (`PRAGMA journal_mode = WAL`) and foreign key enforcement enabled (`PRAGMA foreign_keys = ON`):
- `officials`: Core identity, designation, department, years of service, years in role, qualification, specialisation, assignment, SSO/iGOT identifiers, PBKDF2 hash, admin status.
- `trainings`: Historical records of completed courses, years, and syllabus notes.
- `self_assessment`: Officer-provided self-ratings per competency (0–5).
- `competency_scores`: Objective assessment scores (0–100) and evaluation provenance.
- `enrolments`: Enrolment status (`enrolled`, `in_progress`, `completed`), progress %, hours consumed, pre- and post-test scores, start and completion dates.
- `assessments`: Ingested documents, extracted/generated questions JSON, metadata, submitted answers, percentage scores, and evaluation results.
- `sessions`: Bearer token sessions with creation and expiration timestamps.
- `audit_log`: Append-only event log capturing logins, failed attempts, profile edits, course completions, and RBAC denials.

---

## 5. The AI Core Engines: Algorithmic & Mathematical Specifications

```
                     ┌─────────────────────────────────────────────────────────┐
                     │            User Profile & Administrative Data           │
                     │ (Tenure, Qualifications, Assignment, Trainings, Scores) │
                     └────────────────────────────┬────────────────────────────┘
                                                  │
                                                  ▼
                     ┌─────────────────────────────────────────────────────────┐
                     │         6-Signal Competency Profiler (profiler.py)      │
                     │   Tenure Curve ⊗ Domain Decay ⊗ Semantic Alignment      │
                     └────────────────────────────┬────────────────────────────┘
                                                  │ (Attained Levels + Confidence + Evidence)
                                                  ▼
                     ┌─────────────────────────────────────────────────────────┐
                     │       Prioritised Skill-Gap Analysis (gap.py)           │
                     │  Current Role vs Career Ladder vs Divisional Priorities │
                     └────────────────────────────┬────────────────────────────┘
                                                  │ (Prioritised Gap Vector)
                                                  ▼
                     ┌─────────────────────────────────────────────────────────┐
                     │     Two-Stage Learning Recommender (recommender.py)     │
                     │  Stage 1: 7-Factor Hybrid Score                         │
                     │  Stage 2: Submodular Selection on Decaying Residual Gap │
                     └────────────────────────────┬────────────────────────────┘
                                                  │ (Sequenced Learning Path)
                                                  ▼
                     ┌─────────────────────────────────────────────────────────┐
                     │      Closed-Loop Assessment Engine (mcq.py)             │
                     │  Upload Document ──> Generate MCQs ──> Grade & Feedback │
                     │                        │                                │
                     │                        └─► Write-Back Competency Scores ┘
                     └─────────────────────────────────────────────────────────┘
```

### 5.1. Distributional Semantic Vector Space (`embeddings.py`)
To ensure full air-gapped capability without external network queries or GPU hardware:
1. **Corpus**: Composed of textual descriptions of all 45 competencies, 70 courses, and 14 roles.
2. **Feature Extraction**: `TfidfVectorizer` extracting word 1–2 grams with sublinear term-frequency scaling ($1 + \log(tf)$), stopword pruning, and custom alphanumeric normalisation.
3. **Dimensionality Reduction**: `TruncatedSVD` (Latent Semantic Analysis) projecting the TF-IDF matrix down to 96 orthogonal components, capturing latent synonymy (e.g., mapping "automating survey scrutiny with scripts" to `TEC-PYTHON` and `STA-DATA-QUALITY` without literal string matches).
4. **L2 Normalisation**: All document and query vectors are projected onto the unit hypersphere:
   $$\mathbf{v}_{\text{norm}} = \frac{\mathbf{v}}{\|\mathbf{v}\|_2}$$
   Allowing cosine similarity to be computed as an instantaneous matrix-vector dot product ($\mathbf{A} \mathbf{v}$).
5. **Progressive Transformer Fallback**: If the optional `sentence-transformers` library is present in the environment, the vectorizer transparently switches to the `all-MiniLM-L6-v2` dense neural embedding model without modifying the downstream interface.

---

### 5.2. 6-Signal Competency Profiler & Evidence Trail (`profiler.py`)
The profiler fuses six distinct evidence streams into an explainable competency profile $\{c_i: (\text{level}, \text{confidence}, \text{evidence\_trail})\}$.

```
Signal Hierarchy (Increasing Order of Trust):
Tenure Inference < Self-Assessment < Qualification < Assignment NLP < Training History < Platform Assessment
```

#### Signal 1: Non-Linear Tenure Inference
Tenure in role ($y_{\text{role}}$) models practical on-the-job mastery via a saturating exponential learning curve:
$$f_{\text{tenure}}(y_{\text{role}}) = 0.30 + 0.52 \times \left(1 - e^{-0.35 \times y_{\text{role}}}\right)$$
*Properties*: Attains $\approx 0.65$ within 3 years and plateaus near $0.82$ after 8 years. General government experience adds an auxiliary baseline: $\min(0.35, 0.03 \times y_{\text{total}})$.

**The Domain Absorption Asymmetry**:
Not all skills are learned by sitting in a chair. Nirvana models this asymmetry explicitly:
- Statistical Domain: $1.00$ (100% absorbable on the job)
- Behavioural Domain: $0.95$ (95% absorbable)
- Governance Domain: $0.80$ (80% absorbable)
- Technical Domain: $0.66$ (66% absorbable)
- **Emerging Technologies (`TEC-ML`, `TEC-AI`, `TEC-CLOUD`)**: Multiply the technical absorption by an additional factor of **$0.45$** (net absorption: $0.297$).  
*Impact*: Prevents a 25-year veteran without recent technical training from being falsely profiled as an expert in Cloud or Machine Learning.

#### Signal 2: Educational Qualification Matching
Degree tokens (Ph.D.: 1.0, M.Stat: 0.92, M.Tech: 0.88, M.Sc: 0.85, B.Tech: 0.65, etc.) are matched against the officer's degree and specialisation strings. The text is projected into the semantic index, and top cosine-similar competencies ($\text{sim} > 0.08$) receive a calibrated boost:
$$\text{Level}_{\text{boost}} = 5.0 \times \text{Strength} \times \min(\text{sim} \times 1.6, 0.62)$$

#### Signal 3: Free-Text Current Assignment Parsing
The officer's narrative description of daily duties is semantically indexed. Competencies exhibiting similarity $\text{sim} > 0.10$ receive an additive uplift of $\min(0.9, \text{sim} \times 2.2)$ and push the parameter confidence to $\ge 0.50$.

#### Signal 4: Training History with Half-Life Decay
Completed courses raise the competency levels they teach. However, competencies decay over time unless reinforced. Technical competencies become obsolete much faster than fundamental statistical theory:
$$\text{Half-Life } t_{1/2} = \{\text{technical}: 4\text{ yr}, \text{governance}: 5\text{ yr}, \text{statistical}: 8\text{ yr}, \text{behavioural}: 10\text{ yr}\}$$
$$\text{Recency Weight } w = \max\left(0.45, 0.5^{\frac{\text{Current Year} - \text{Training Year}}{t_{1/2}}}\right)$$
$$\text{Attained Level} = \text{Delivered Level} \times (0.55 + 0.45 \times w)$$

#### Signal 5: Self-Assessment Damping
Self-ratings are notoriously optimistic. Rather than replacing the inferred level, self-assessment is blended with the prior model and regressed toward empirical evidence:
$$\text{Level}_{\text{blended}} = 0.62 \times \text{Level}_{\text{inferred}} + 0.38 \times \text{Level}_{\text{self}}$$

#### Signal 6: Objective Platform Assessments (Dominant Signal)
Objective test results from the AI Assessment Engine supersede theoretical inferences. A test percentage score $P \in [0, 100]$ translates to a measured level $\text{Measured} = 5.0 \times (P / 100)$:
$$\text{Level}_{\text{fused}} = 0.75 \times \text{Measured} + 0.25 \times \text{Level}_{\text{prior}}$$
Confidence jumps to **$0.95$**, and the exact score and quiz ID are appended to the officer's evidence log.

---

### 5.3. Prioritised Skill-Gap Analysis Engine (`gap.py`)
The engine evaluates the official against three simultaneous targets:
1. Current Role Target Profile ($\mathbf{T}_{\text{current}}$)
2. Career Ladder Next-Role Target Profile ($\mathbf{T}_{\text{next}} = \max_{r \in \text{NextRoles}} \mathbf{T}_r$)
3. Divisional Strategic Priorities ($S_{\text{dept}} \subset \text{Competencies}$)

#### Priority Ranking Formula
For each competency $i$, the raw gap is $G_i = \max(0, T_{\text{current}, i} - \text{Level}_i)$. Gaps are ranked by:
$$\text{Priority Score}_i = (G_i \times \text{crit}_i \times 18.0) + (12.0 \cdot \mathbb{I}_{i \in S_{\text{dept}}}) + (8.0 \cdot \mathbb{I}_{i \in \text{Emerging}}) + \max(0, G_{\text{next}, i} - G_i) \times 6.0 + (1.0 - \text{conf}_i) \times 5.0$$
- **Criticality Multiplier**: Role-critical competencies carry $\text{crit}_i = 2.0$ (ordinary = $1.0$). A 1-level shortfall in a critical skill outranks a 1.5-level gap in an optional skill.
- **Uncertainty Incentive**: Adding $(1 - \text{conf}_i) \times 5.0$ pushes low-confidence inferences to the top of the priority list, cueing the official to take an assessment.

#### Overall Role & Promotion Readiness Metrics
Readiness represents the percentage of critical-weighted target competency levels met:
$$\text{Readiness } (\%) = 100 \times \frac{\sum_i \text{crit}_i \times \min(\text{Level}_i, T_i)}{\sum_i \text{crit}_i \times T_i}$$

---

### 5.4. Two-Stage Learning Pathway Recommender (`recommender.py`)

#### Stage 1: Multi-Factor Hybrid Course Scoring
Every course in the catalogue receives a composite relevance score:
$$S(c) = \sum_{k} w_k \cdot \text{Component}_k$$

| Component | Weight ($w_k$) | Definition & Mathematical Formula |
|---|---|---|
| **Competency Coverage** | $0.46$ | Saturating utility over prioritized gaps: $1 - \exp\left(-1.05 \sum_{i} \text{Closes}_{c,i} \cdot \frac{\text{Priority}_i}{\text{MaxPriority}}\right)$ |
| **Semantic Relevance** | $0.16$ | Cosine similarity between course vector and gap-weighted requirement query |
| **Level Fit** | $0.13$ | Gaussian distance penalty: $\exp(-0.55 \cdot (\text{Delivered} - (\text{Current} + 1.25))^2)$ |
| **Divisional Priority** | $0.09$ | Proportional overlap with division's declared capacity priorities |
| **Collaborative Signal**| $0.07$ | Damped peer completion frequency: $\frac{\log(1 + n_{\text{peers}})}{\log(1 + n_{\text{max}})}$ |
| **Course Quality** | $0.05$ | Normalized star rating: $\frac{\text{Rating} - 3.5}{1.5} \in [0, 1]$ |
| **Emerging Tech** | $0.04$ | Mandate bonus for closing AI, ML, or Cloud competencies |

#### Stage 2: Greedy Submodular Selection with Decaying Residual Gap Vector
To construct a cohesive pathway rather than an unranked list of similar courses:
1. Initialize the residual gap vector: $\mathbf{R}^{(0)} = \mathbf{G}$.
2. While total pathway hours $\le 140$ and course count $\le 8$:
   - For each candidate course $c$, evaluate the marginal gain:
     $$\Delta(c) = \sum_{i} \min(\text{Delivered}_{c,i} - \text{Level}_i, R^{(t)}_i) \times \frac{\text{Priority}_i}{\text{MaxPriority}}$$
   - Compute learning efficiency normalized by course commitment:
     $$\text{Efficiency}(c) = \frac{0.75 \cdot \Delta(c) + 0.25 \cdot S(c) \cdot 2.0}{\sqrt{\max(\text{Duration}_c, 4)}}$$
   - Pick $c^* = \arg\max_c \text{Efficiency}(c)$.
   - Decay the residual gap vector for competencies covered by $c^*$ using decay factor $\gamma = 0.55$:
     $$R^{(t+1)}_i = R^{(t)}_i \times \gamma$$
3. **Sequencing**: Selected courses are sequenced into stages: **Foundation $\to$ Intermediate $\to$ Advanced**.
4. **Projected Uplift**: Simulates the officer's profile assuming an 85% realization rate of delivered competency levels, re-computing final role readiness.

---

### 5.5. AI Intelligent Assessment Engine (`mcq.py`)
Generates objective assessments from raw unstructured documents and provides instant evaluation.

```
Upload (.docx, .pptx, .pdf, .txt)
       │
       ▼
Text Extraction (Zero-dependency OOXML XML parsing for docx/pptx)
       │
       ▼
Sentence Segmentation & Informativeness Scoring (Definitional cues, numeric tokens, anaphora penalty)
       │
       ▼
Document-Specific TF-IDF Key-Phrase Matrix
       │
       ▼
Question Generation Strategies
 ├── Cloze / Fill-in-the-Blank (Blanking high-importance nominal spans)
 ├── Definitional ("Which of the following best describes X?")
 └── Numeric Statements ("What value completes this statement?")
       │
       ▼
Mid-Similarity Band Distractor Selection (Cosine similarity 0.06 - 0.88; overlap and non-nominal rejection)
       │
       ▼
Question Validation & Answer Key Masking
       │
       ▼
Instant Grading ──> Narrative Feedback ──> Closed-Loop Profile Write-Back
```

#### Document Parsing:
- **DOCX & PPTX**: Pure Python standard library `zipfile` extraction reading `word/document.xml` and `ppt/slides/slide*.xml`, stripping XML tags and normalizing whitespace.
- **PDF**: Automatic cascading support via `pypdf` or `pdfminer.six`.
- **Text/Markdown/HTML/CSV**: Native unicode decoding with HTML tag stripping.

#### Informativeness Scoring:
Sentences are scored based on length bounds (12–40 words), definitional markers (`"is defined as"`, `"refers to"`, `"consists of"`, `"comprises"`), numeric indicators, and key-phrase density. Sentences with unresolved anaphora (`"however"`, `"therefore"`, `"this"`, `"it"`, `"they"`) are penalized.

#### Key-Phrase Mining:
A local `TfidfVectorizer` (sublinear term-frequency, 1–3 n-grams) is fitted exclusively on the document's own sentences. A strict non-nominal filter discards conjunctions, prepositions, and verbs (`"because"`, `"meanwhile"`, `"includes"`, `"depends"`), guaranteeing that extracted blanks represent valid noun entities.

#### Mid-Similarity Band Distractor Generation:
The greatest flaw in automatic question generators is producing distractors that are either absurdly obvious or accidentally correct synonyms. Nirvana solves this with the **Mid-Similarity Band**:
- Each candidate phrase has a context vector $\mathbf{c}_p$ computed as the centroid of the sentence vectors it appears in.
- Distractors are drawn from the cosine similarity window:
  $$0.06 \le \cos(\mathbf{c}_p, \mathbf{c}_d) \le 0.88$$
- **Rejection Rules**: Options are rejected if they are substrings of the answer, if the answer is a substring of the option, or if word-overlap Jaccard similarity exceeds $0.60$.
- **Numeric Distractor Generator**: For numerical answers, realistic magnitudes are scaled ($0.5\times, 0.75\times, 1.25\times, 1.5\times, 2.0\times$), preserving prefixes, currencies (₹, $), and units (%, crore, lakh).

#### Dual-Mode Generation, Bilingual Engine & Fallback:
1. **Local Ollama LLM Acceleration (Default)**:
   - Connects directly to local Ollama daemon (`http://localhost:11434/api/generate`) executing `qwen2.5-coder:7b` with full NVIDIA RTX GPU offload.
   - Generates high-pedagogy MCQs with custom system prompts enforcing Bloom's taxonomy (`Remember`, `Understand`, `Apply`, `Analyze`).
   - Dynamic timeout scaling: `max(180, int(max_tokens / 15))` up to 260 seconds prevents premature termination on large question batches.
   - Live color-coded terminal telemetry outputs latency, prompt tokens, generation speed, and engine status in real time.
2. **Bilingual Assessment Engine (`English / द्विभाषी हिन्दी`)**:
   - The user can toggle between English, Hindi, and Bilingual modes.
   - In bilingual mode, prompts enforce parallel dual-language stems and options:
     - Stem: `[English Question Stem] / [हिन्दी प्रश्न]`
     - Options: `[English Option] / [हिन्दी विकल्प]`
   - When running on the offline local NLP fallback, the engine automatically attaches bilingual cues, ensuring accessibility across linguistic backgrounds.
3. **Smart Question Clamping & Document Sentence Exhaustion**:
   - To preserve assessment integrity and eliminate hallucinations, requests are capped at 25 questions per quiz.
   - The local NLP segmenter only constructs questions from genuine, informative sentences. If an uploaded document has fewer informative sentences than requested (e.g. 21 usable sentences yielding 17 valid questions), the engine cleanly informs the user rather than inventing artificial questions.
4. **Instant Curated Bank Acceleration (`match_curated_note`)**:
   - For official live demonstrations during hackathon presentations, signature phrases in the 5 official training notes trigger instant retrieval from `backend/data/curated_assessments.py`.
   - Returns verified, high-pedagogy questions in `<0.05s` with zero latency, while preserving full generative AI execution for all custom and uploaded documents.

#### Closed-Loop Profile Write-Back & Instant Refresh:
When an official submits answers:
1. The engine grades all responses, calculates competency-specific percentages, and updates the `competency_scores` SQLite table using running average aggregation:
   $$\text{Score}_{\text{new}} = \frac{\text{Score}_{\text{existing}} + \text{Score}_{\text{measured}}}{2.0}$$
2. The official's role readiness and promotion readiness update instantly.
3. The profiler widens or narrows active skill gaps, reprioritizing the candidate's learning pathway.
4. The Virtual Assistant receives the fresh competency signals in its live prompt context.
5. The frontend invalidates its client-side cache (`App.cache = null`), ensuring that navigating back to the Dashboard or Profile displays the new scores without requiring a page reload.

#### Resumable Assessments & Historical Review:
- All in-progress quiz states are mirrored to `sessionStorage` and SQLite.
- The "Previous assessments" table provides one-click actions:
  - **"Resume Quiz →"**: Re-opens unsubmitted quizzes so candidates can complete them seamlessly.
  - **"Review (X%) →"**: Opens the fully evaluated assessment with correct vs. selected answers, color-coded badges, and grounded source explanations.
  - **"📄 DOCX"**: Instantly downloads the question paper as a Microsoft Word document (.docx) directly from the table.
  - **"🖨️ Print"**: Opens the official formatted question paper print preview.

#### Microsoft Word (.docx) Question Paper & Answer Key Generator (`docx_export.py`):
- **Zero External Dependencies**: Built entirely with Python's standard library `zipfile` and OpenXML schemas—operates 100% offline without needing `python-docx` or internet access.
- **Official MoSPI Exam Layout**:
  - Government of India & MoSPI DIID header with National Statistical Systems branding.
  - Candidate metadata table (Officer Name, Designation, Division, Source Material, Date, 70% Benchmark).
  - Formal exam instructions block for candidates.
  - Numbered question stems with Bloom taxonomy levels, difficulty ratings, and mapped competency tags.
  - Printable checkbox options `[ ] A. ...` for offline pen-and-paper examinations.
  - Page-separated **Official Answer Key & Explanations** section with verified ground-truth rationales.
  - Candidate signature and Authorized Cadre Evaluator verification blocks.
- **Export Endpoints**:
  - `GET /api/assessments/<aid>/export-docx?with_answers=0|1`: Exports any stored assessment from SQLite.
  - `POST /api/assessments/export-docx`: Generates a `.docx` file dynamically from active quiz payloads.

#### Printable Question Paper & Evaluation Certificate Engine:
- **Print Question Paper**: Generates an official, publication-ready MoSPI examination paper complete with candidate header, instructions, and checkboxes, triggering `window.print()` for instant A4 printing or PDF saving.
- **Evaluation Certificate**: High-resolution **Government of India · MoSPI Competency Evaluation Certificate** with overall score ring, competency benchmark verdict, question evidence table, and unique cryptographic verification UID (`NIRVANA-EVAL-XXXX`).

#### In-App Multi-Format Document Reference & PDF Viewer:
- **Dual PDF Embed**: Features an in-app viewer utilizing `<object data="${fileUrl}#toolbar=1&navpanes=1" type="application/pdf">` with an embedded `<iframe>` fallback, ensuring reliable rendering with zoom and page navigation across Chrome, Edge, and Firefox.
- **Native Office Document Cards (.docx, .pptx)**: When uploading Word or PowerPoint documents, instead of dumping unreadable binary text, the modal displays an informative document inspection card detailing file metadata and explaining how Nirvana's backend parser extracts headings and tables natively.
- **Formatted Text Reader (.txt, .md, .csv, .html)**: Monospace reader with word counts and clean line-break handling.
- **Modal Controls**: Top toolbar includes `↗ Open Tab` (dedicated browser tab), `⬇ Download` (local file saving), and `✕ Close` (with <kbd>Esc</kbd> key support).

---

### 5.6. Grounded Virtual Assistant (`assistant.py`)
A Retrieval-Augmented Virtual Assistant designed to guide officials without hallucination:
- **Rule-Based Intent Classifier**: Maps queries to 8 functional intents (`recommend`, `gap`, `promotion`, `course_info`, `search`, `concept`, `progress`, `platform`).
- **Context Retrieval**: Pulls live competency profile, active gaps (updated directly from recent assessments), top learning path stages, next roles, and catalogue matches for the querying official.
- **Strict Anti-Hallucination Guardrail**: In LLM mode, the assistant is constrained by prompt to answer *only* from the supplied JSON facts. In local mode, a deterministic natural-language generation (NLG) engine synthesizes plain-English responses. It never invents course titles or administrative procedures.

---

### 5.7. Predictive Workforce Intelligence & Capacity Planning (`analytics.py`)

#### Inspectable 3-Year Forecasting Model
Unlike uninterpretable neural forecasts, Nirvana provides an inspectable parametric projection:
$$Demand_t = Demand_0 \times (1 + g)^t$$
$$Supply_t = Supply_0 + u \times t$$
$$\text{Risk}_t = \max(0, Demand_t - Supply_t) \times \text{Criticality}_{\text{avg}} \times \left(0.4 + 0.6 \times \frac{\text{Officials Exposed}}{N}\right)$$

- **Annual Demand Growth ($g$)**: Base rate of $3\%$, plus $16\%$ if the competency is emerging, $+2.5\%$ for each division listing it as a priority, $+4\%$ for technical competencies, $+3\%$ for governance competencies (capped at $32\%$/year).
- **Observed Annual Supply Uplift ($u$)**: Computed directly from the department's actual completion records: $u = \min(0.55, 0.08 + 0.11 \times \text{Completions per head per year})$.
- **Risk Categorisation**: Categorized into High (Risk $\ge 12$), Medium (Risk $\ge 6$), or Low bands.

#### Capacity Planning:
Converts aggregate workforce gap points into total training hours using the standard NSSTA empirical planning ratio: **9 contact hours per 1.0 competency gap level**.  
Programmes in the catalogue are ranked by **Value-Per-Hour**:
$$\text{Value Per Hour} = \frac{\sum_{c \in \text{Covered}} \text{Aggregate Gap}_c}{\text{Duration Hours}}$$
This provides leadership with an actionable commissioning list maximizing capability per rupee spent.

---

### 5.8. Pluggable LLM Provider Abstraction (`llm.py`)
Nirvana supports both on-premise local models and hosted foundation models without importing bulky vendor SDKs. HTTP requests are made using Python standard library `urllib.request`:
- **Local Ollama on GPU (Default & Recommended)**: Connects to local Ollama on `http://localhost:11434`, utilizing `qwen2.5-coder:7b` (or any installed model) with NVIDIA CUDA GPU acceleration. Completely private, air-gapped, zero-cost, and high-speed.
- **Cloud Providers**: Seamlessly switches to `openai` (GPT-4o-mini), `anthropic` (Claude-3.5-Haiku), or `gemini` (Gemini-1.5-Flash) if configured via environment variables.
- **Custom Gateways**: Supports internal departmental gateways via `LLM_BASE_URL` (e.g. NIC / Bhashini or on-prem vLLM).
- **Air-Gapped Offline Fallback**: If Ollama or cloud models are unreachable, the system automatically falls back to the deterministic local NLP extraction engine without crashing or throwing errors.

---

## 6. iGOT Karmayogi Integration Architecture (`igot.py`)

All interaction with the government's iGOT Karmayogi platform is routed through `backend/igot.py`:

```
                 ┌──────────────────────────────────────┐
                 │       Platform Business Logic        │
                 │   (Recommender, Gap Engine, UI)      │
                 └──────────────────┬───────────────────┘
                                    │ Canonical Course Record
                                    ▼
                 ┌──────────────────────────────────────┐
                 │          backend/igot.py             │
                 │  - Normalisation to Internal Shape   │
                 │  - Mode Switching (Demo vs Live)     │
                 │  - Graceful Fallback & Degradation   │
                 └───────┬──────────────────────┬───────┘
                         │                      │
             Live Mode   │                      │ Demo Mode
                         ▼                      ▼
           ┌───────────────────────┐  ┌───────────────────┐
           │ Karmayogi REST APIs   │  │ Bundled Catalogue │
           │ - /content/v1/search  │  │ (55 iGOT +        │
           │ - /course/v1/enrol    │  │  15 NSSTA TPAC)   │
           │ - /user/v1/competency │  └───────────────────┘
           └───────────────────────┘
```

- **Configuration**:
  - `IGOT_MODE`: `demo` (default) or `live`
  - `IGOT_BASE_URL`: e.g., `https://igotkarmayogi.gov.in/api`
  - `IGOT_API_KEY`: Departmental bearer token
  - `IGOT_ORG_ID`: Ministry MDO identifier
- **Data Normalisation**: Incoming payloads from `/content/v1/search` are normalized into the internal course shape (`id`, `title`, `provider`, `level`, `duration_hours`, `competencies`, `rating`).
- **Resilience & Graceful Degradation**: If live API calls time out or return errors, the adapter immediately serves the cached catalogue, marks `degraded: true`, and surfaces the diagnostic on the System & Audit dashboard without interrupting end users.
- **Competency Write-Back**: `push_competency_scores()` translates assessment results into the Karmayogi competency format (`/user/v1/competency/update`), syncing official scores back to the national civil service registry.

---

## 7. Security, Access Control & Governance

1. **Authentication & Token Management**:
   - Token-based session authentication (`Authorization: Bearer <token>`).
   - Tokens generated using cryptographically secure randomness (`secrets.token_urlsafe(32)`).
   - Server-side revocation support (`DELETE /api/auth/logout`) and automated 12-hour session expiry.
   - Designed to sit behind Government SSO (Parichay/Jan Parichay/NIC SSO) by accepting verified SAML/OIDC assertions directly at `/api/auth/login`.

2. **Password Storage**:
   - Industry-standard **PBKDF2-HMAC-SHA256** with **120,000 iterations**, a unique 16-byte random salt per user, and constant-time string comparison (`hmac.compare_digest`). Zero third-party C-extensions required.

3. **Role-Based Access Control (RBAC)**:
   - Explicit enforcement on every `/api/admin/*` endpoint via the `@admin_required` decorator.
   - Non-admin attempts to access admin endpoints are blocked with HTTP 403 and automatically logged to the append-only audit trail as `rbac.denied`.

4. **SQL Injection Elimination**:
   - 100% of database queries use parameterised statements (`?` placeholders). No dynamic SQL concatenation exists in the codebase.

5. **Upload Security & Denial-of-Service Defense**:
   - Hard 8 MB upload ceiling (`MAX_CONTENT_LENGTH = 8 * 1024 * 1024`), enforced by both Flask and early buffer truncation.
   - Strict extension allow-list: `.txt`, `.md`, `.markdown`, `.docx`, `.pptx`, `.pdf`, `.html`, `.htm`, `.csv`, `.tsv`, `.json`. Executables and dangerous file types are rejected immediately with HTTP 400.

6. **Transport Security Headers**:
   - Every HTTP response is hardened with:
     - `X-Content-Type-Options: nosniff`
     - `X-Frame-Options: SAMEORIGIN`
     - `Referrer-Policy: same-origin`
     - `Content-Security-Policy: default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:`

7. **Auditability**:
   - Append-only `audit_log` table recording user ID, action, JSON details, and UTC timestamps for logins, auth failures, profile updates, assessment submissions, and access denials.

### 7.1. Standard Seeded Personas & Credentials
The platform seeds 72 synthetic civil servants across 14 job cadres into SQLite on first launch. For evaluation and live demonstrations, two primary personas are pre-configured:

| Persona | Name | Identifier / Email | Password | Role & Cadre | Department | Key Demonstration Features |
|---|---|---|---|---|---|---|
| **Learner** | **Riyoko Karasuke** | `learner@mospi.gov.in` | `learner123` | `ROLE-SSO` (Senior Statistical Officer) | National Accounts Division | 6-Signal Profiling, Domain Decay, Promotion Gap Vector, Submodular Learning Path, Document-to-Assessment AI & Closed-Loop Profile Update |
| **Administrator** | **Saksham Mittal** | `admin@mospi.gov.in` | `admin123` | `ROLE-DIR` (Director) | Field Operations Division | Full 72-Officer Workforce Overview, Divisional Competency Heatmap, 3-Year Supply/Demand Forecast, Capacity Planning Commissioning Schedule, Audit Log |

---

## 8. Complete REST API Reference

All requests and responses use `application/json` (except document upload which uses `multipart/form-data`). Authenticated routes require `Authorization: Bearer <token>`. The backend is cleanly structured into **modular Flask Blueprints** located in `backend/routes/`:

### 8.1. System & Authentication Blueprints (`system_bp`, `auth_bp`)
- `GET /api/health`: Health status, active semantic backend, LLM engine status (`ollama:qwen2.5-coder:7b` / cloud / local), iGOT mode, and total officials.
- `GET /api/framework`: Returns the 45 competencies, 4 domains, 6 proficiency levels, 14 roles, and 12 departments.
- `POST /api/auth/login`: `{identifier, password}` $\to$ `{token, expires_at, user}` (validates against PBKDF2 hash).
- `POST /api/auth/logout`: Revokes the current session token in SQLite.
- `GET /api/me`: Returns the authenticated user's profile DTO.

### 8.2. Learner Blueprint (`learner_bp`)
- `GET /api/me/profile`: Returns full profile, inferred levels, confidence ratings, evidence trails, and domain averages.
- `PUT /api/me/profile`: Updates qualification, experience, assignment text, training history, and self-assessments; recomputes competencies and clears user cache.
- `GET /api/me/gaps`: Returns role readiness %, promotion readiness %, and ranked list of gaps with criticality markers.
- `GET /api/me/recommendations?limit=12`: Returns Stage-1 scored candidate courses with 7-component breakdowns.
- `GET /api/me/path`: Returns Stage-2 sequenced pathway (Foundation $\to$ Intermediate $\to$ Advanced), total hours, estimated weeks, and projected readiness uplift.
- `GET /api/me/enrolments`: Lists all courses enrolled by the official with progress %.
- `POST /api/me/enrol`: `{course_id}` $\to$ Enrolls user in course (dispatched to iGOT in live mode).
- `POST /api/me/enrolments/<id>/progress`: `{progress}` $\to$ Updates course completion % and recalculates profile upon 100% completion.

### 8.3. Unified Catalogue Blueprint (`catalogue_bp`)
- `GET /api/catalogue?q=&source=&level=`: Searches and filters 70 courses (iGOT + NSSTA) by semantic similarity, source, and level.
- `GET /api/catalogue/<id>`: Returns detailed course metadata and delivered competency levels.

### 8.4. Assessment Engine Blueprint (`assessments_bp`)
- `POST /api/assessments/generate`: Accepts JSON `{text, count, difficulty, language, title}` or multipart form file upload (`.docx`, `.pptx`, `.pdf`, `.txt`) $\to$ Generates assessment questions (answer key masked).
- `POST /api/assessments/<id>/submit`: `{responses: {Q1: 2, ...}}` $\to$ Returns score %, per-question explanation verdicts, Bloom tags, and writes back measured competency scores to `competency_scores` table.
- `GET /api/assessments`: Lists past assessment runs and scores for the officer (used by "Previous assessments" table).
- `GET /api/assessments/<id>`: Retrieves past assessment details for resumption or historical review.
- `GET /api/assessments/<aid>/export-docx?with_answers=0|1`: Generates and streams an official Microsoft Word (`.docx`) file for offline pen-and-paper assessments or archival.
- `POST /api/assessments/export-docx`: Accepts `{title, questions, source_name, meta, result, include_answers}` to dynamically generate and download a Word document for active quizzes.

### 8.5. Learning Assistant Blueprint (`assistant_bp`)
- `POST /api/assistant`: `{message, history}` $\to$ Context-grounded response citing official course and competency sources, tailored to the officer's live skill gaps.
- `GET /api/assistant/prompts`: Returns recommended starter prompts for the officer.

### 8.6. Administrator Analytics Blueprint (`admin_bp` - Requires `is_admin = 1`)
- `GET /api/admin/overview`: Workforce headcount, average readiness, readiness bands, top gaps, training effectiveness index, divisional heatmap.
- `GET /api/admin/competencies`: All 45 competencies ranked by aggregate shortfall, supply vs demand, and coverage %.
- `GET /api/admin/forecast`: 3-year projected demand, supply, and risk scores per competency.
- `GET /api/admin/capacity-plan`: Total officer-hours and officer-days needed, priority gaps, and ranked commissioning list.
- `GET /api/admin/officials`: Register of all officials with individual readiness scores and primary gaps.
- `GET /api/admin/audit`: Last 100 administrative and security audit events.

---

## 9. Frontend Architecture & UI/UX Design System

### Technology: Vanilla HTML5 / Semantic CSS / Native JavaScript SPA
- **Zero build step**: No Babel, Webpack, Vite, or npm installs required.
- **Hash-Based Router**: `#/<route>` mapping to distinct views; manages browser history, authentication redirects, and role gates.
- **Modular Learner Views (`frontend/js/views/`)**:
  - `common.js`: Reusable learner widgets, course card renderer, course details modal, status badges.
  - `view-dashboard.js`: Executive summary cards, readiness radial rings, active pathway preview, recent learning.
  - `view-gaps.js`: Full 45-competency gap analysis table, domain breakdowns, target vs. attained comparisons.
  - `view-path.js`: Sequenced 3-stage learning pathway with submodular deduplication and uplift simulation.
  - `view-catalogue.js`: Unified course search with live semantic filtering, level selectors, and provider tabs.
  - `view-learning.js`: Personal learning tracker with progress sliders and completion simulations.
  - `view-assess.js`: Dual-engine assessment generator, bilingual options, past quiz resumption, and official evaluation certificate generator.
  - `view-assistant.js`: Conversational AI tutor interface with prompt suggestions and grounding citations.
  - `view-profile.js`: Multi-signal competency radar, qualification/experience editor, and evidence audit trails.
- **Hand-Crafted Inline SVG Charts (`charts.js`)**:
  - `chart_radar`: Multi-series polygon radar charts comparing attained vs. target levels.
  - `chart_donut`: Multi-segment donut charts with center totals.
  - `chart_columns`: Scaled vertical bar charts with domain-specific color tokens.
  - `chart_hbar`: Horizontal progress/gap comparison bars with sub-labels.
  - `chart_projection`: 3-year demand vs. supply trajectory charts with shaded fill areas.
  - `chart_ring`: Radial progress rings with ghost benchmarks.

### Design System & Accessibility (`frontend/css/app.css`):
- **Aesthetic**: Deep, refined dark theme crafted for prolonged analytical work.
- **High-Contrast Form Controls**:
  - Native `<select>` dropdowns and `<option>` elements are styled with `#0f172a` dark backgrounds and `#f8fafc` text, ensuring high contrast across all browsers on Windows, macOS, and Linux.
- **Official Print / PDF Certificate Subsystem**:
  - `App.actions["print-evaluation"]` compiles a dedicated, high-resolution A4 Government of India evaluation certificate in a printable popup window.
  - Clean `@media print` CSS strips dark theme elements and renders official typographic layouts with verification UIDs and signature blocks.
- **Color Palette Tokens**:
  - `--bg`: `#070A0F` (Ground canvas)
  - `--raised`: `#0D1117` (Sidebars, headers)
  - `--card`: `#111722` (Card surfaces)
  - `--border`: `rgba(255,255,255,0.08)` (Crisp structural borders)
  - `--accent`: `#4F8CFF` (Primary blue, Statistical domain)
  - `--cyan`: `#22D3EE` (Technical domain)
  - `--warn`: `#FBBF24` (Governance domain, target markers)
  - `--violet`: `#8B5CF6` (Behavioural domain, AI features)
  - `--ok`: `#34D399` (Met targets, correct answers)
  - `--danger`: `#FB7185` (Critical gaps, incorrect answers)
- **Interaction Layer (`fx.js`)**:
  - Unobtrusive trailing cursor ring.
  - Card spotlight gradients following mouse position.
  - Magnetic CTA buttons (`data-magnetic`).
  - Staggered animations with automatic suppression for `prefers-reduced-motion`.

---

## 10. Execution, Configuration & Testing Suite

### 10.1. One-Click Launch & Upfront Engine Selector (`Start_Nirvans.bat` & `run.py`)
A clean, robust launcher with an upfront interactive AI engine menu:
1. **3-Tier Pluggable AI Selector**:
   - `[1] Cloud AI (Google Gemini Flash)`: ~1.5–2.5s response time (Online, cloud-powered).
   - `[2] Local LLM (Ollama GPU)`: ~3–5s response time (100% Offline, NVIDIA CUDA offload).
   - `[3] Local NLP Pipeline (Rule-Based Engine)`: <0.2s instant (100% Offline, deterministic).
   - `[Enter]`: Automatically boots into the saved engine from the last session.
2. **Session Memory**: Remembers preference in `.last_engine` so subsequent runs launch straight away in 0.1s.
3. **Automated Subsystem Management**: Checks if Ollama is online; if selected and offline, automatically spawns the background server daemon (`ollama serve`).
4. **Dual Multi-Interface Binding**: Binds to `0.0.0.0:5000` so the platform is accessible simultaneously on `localhost` and local Wi-Fi.
5. **Auto-Browser Opening**: Automatically pops up the default browser to `http://localhost:5000` after 1.5 seconds.

### 10.2. Live Wi-Fi & Mobile Judging Mode
Nirvana enables instant hands-on mobile evaluation for judges and officials:
- **Instant Dynamic QR Code (`WIFI_QR_CODE.png`)**: Upon startup, `run.py` automatically detects the machine's active Wi-Fi IPv4 address and renders a dynamic QR code (`WIFI_QR_CODE.png`). Evaluators can scan the QR code from their smartphone or tablet to immediately access the responsive platform without typing IPs.
- **Non-Blocking Mobile Fonts**: Google Fonts load asynchronously with system font fallbacks, guaranteeing instantaneous sub-50ms page renders even on offline hotspots.
- **Live Terminal Telemetry**: As evaluators tap through competencies, generate assessments, or download DOCX files on their phones, the CMD terminal streams real-time HTTP requests, response status codes, and latency in live color.

### 10.3. Offline Air-Gapped Model Portability (`Export_Local_Models.bat` & `Import_Local_Models.bat`)
For zero-internet hackathon venues and air-gapped government servers:
- **`Export_Local_Models.bat`**: Scans the local Ollama registry, packages required model manifests, weights, and layers into a standalone archive on a portable USB drive.
- **`Import_Local_Models.bat`**: Ingests the model archive onto the target air-gapped machine without requiring internet access or re-downloading model weights.
- Detailed migration instructions are documented in [`HOW_TO_TRANSFER_TO_ANOTHER_PC.md`](file:///c:/Users/Asus/Desktop/nirvans_2/HOW_TO_TRANSFER_TO_ANOTHER_PC.md).

### 10.4. Nirvana Developer Suite (`dev.py`)
To enable engineers to test and debug individual subsystems in complete isolation without running the entire application stack:
```bash
python dev.py assistant [message]   # Interactive terminal chat with grounded AI Assistant
python dev.py mcq [doc_path]        # Test document parsing and MCQ generation independently
python dev.py analytics [--official ID] # Inspect competency profiling and skill gaps
python dev.py llm                   # Benchmark Ollama GPU latency and tokens/second
python dev.py test [case]           # Run fast unit tests across single or all modules
python dev.py serve                 # Run full web platform with live terminal telemetry
```

### 10.5. Preflight & Port Conflict Negotiation (`run.py`):
- Checks Python version ($\ge 3.9$) and required imports (`flask`, `sklearn`, `numpy`).
- Supports `--host 0.0.0.0` and `--port <PORT>` CLI flags.
- Automatically resolves port collisions (e.g. AirPlay on 5000) by falling forward to the next available safe port.
- Automatically initializes SQLite database with 72 synthetic officials on first launch.

### 10.6. Environment Variables:
```bash
# General Server
PORT=5000
NIRVANS_DB=instance/nirvans.db

# Local Ollama LLM (Default)
LLM_PROVIDER=ollama
LLM_MODEL=qwen2.5-coder:7b
OLLAMA_HOST=http://localhost:11434

# Optional Hosted LLM (OpenAI, Anthropic, Gemini, or On-Prem Gateway)
LLM_PROVIDER=openai              # openai | anthropic | gemini
LLM_API_KEY=sk-...
LLM_MODEL=gpt-4o-mini
LLM_BASE_URL=https://...         # Optional gateway override

# Optional iGOT Karmayogi Live Mode
IGOT_MODE=live                   # demo | live
IGOT_BASE_URL=https://igotkarmayogi.gov.in/api
IGOT_API_KEY=...
IGOT_ORG_ID=...
```

### 10.7. Verification & Testing:
Run the comprehensive 72-test suite with zero extra dependencies:
```bash
python -m unittest discover -s tests -v
```
*(Status: 72/72 tests passed, 100% success rate — OK, Exit Code 0)*

**Test Coverage Breakdown (72 Tests Across 10 Subsystems)**:
- `TestFrameworkIntegrity` (5 tests): Verifies competency ID uniqueness across all 45 competencies, course mapping integrity, role coverage, critical competencies, and acyclic career ladders.
- `TestSemanticIndex` (3 tests): Validates L2 normalization, query-to-competency semantic clustering, and semantic course search.
- `TestProfiler` (7 tests): Tests tenure monotonicity, training decay half-lives, assessment dominance, and emerging-tech tenure dampening.
- `TestGapAnalysis` (5 tests): Verifies readiness %, gap calculation, and critical-weight priority ranking.
- `TestRecommender` (7 tests): Tests hybrid scoring, exclusion of completed courses, submodular de-duplication, and stage sequencing.
- `TestAssessmentEngine` (12 tests): Tests question generation count, 4 distinct options, distractor overlap rejection, Bloom tagging, docx/pptx extraction, and instant evaluation.
- `TestAssistant` (2 tests): Validates intent classification, grounding, citations, and absence of hallucinated courses.
- `TestAnalytics` (6 tests): Validates workforce distribution, monotonic demand/supply forecast curves, training effectiveness index, and capacity planning.
- `TestIGOTAdapter` (2 tests): Tests normalisation of live iGOT schemas and demo catalogue fallback.
- `TestAPI` (23 tests): Full end-to-end integration tests covering PBKDF2 hashing, bearer tokens, RBAC denial auditing, profile modification, assessment workflow, file upload guards, SPA routing, and security headers.

---

## 11. Anticipated Questions & Evaluator FAQ (Cheat Sheet for AI Tools)

When querying or reviewing Nirvana, use the following technical justifications:

#### Q1: "Why does Nirvana use TF-IDF + TruncatedSVD instead of ChromaDB / Pinecone / OpenAI embeddings?"
> **Answer**: Nirvana was designed for government statistical organizations that may operate on air-gapped intranets without continuous internet access, GPUs, or recurring API budgets. `scikit-learn`'s TF-IDF + TruncatedSVD creates an instantaneous, zero-cost, 96-dimensional distributional semantic vector space that captures semantic similarity (e.g., matching "IIP scripts" to `TEC-PYTHON`) in under 0.3 seconds. Furthermore, if `sentence-transformers` is installed, the system automatically upgrades to dense neural embeddings without any code change.

#### Q2: "How does Nirvana prevent recommending 4 Python courses to someone who has a Python gap?"
> **Answer**: By using **Stage-2 Greedy Submodular Selection with a Decaying Residual Gap Vector**. Instead of simply sorting courses by similarity, once a course is selected into the pathway, the open gaps it addresses decay by 45% ($\gamma = 0.55$). The next course is chosen based on *marginal gain per learning hour*. A second Python course provides diminishing marginal utility, allowing other critical competencies (e.g., Sampling or Data Quality) to be selected.

#### Q3: "Why doesn't a 20-year veteran officer automatically get a Level 5 in Cloud Computing or Machine Learning?"
> **Answer**: The profiler incorporates **Domain-Differentiated Absorption Factors**. While traditional survey design is 100% absorbable on the job through tenure, emerging technologies (`TEC-ML`, `TEC-CLOUD`) are dampened by a 45% multiplier on top of the technical domain's 66% baseline (effective absorption $\approx 30\%$). Officers can only attain advanced ratings in emerging technologies through formal training or objective platform assessments.

#### Q4: "How does the document parser extract text from DOCX and PPTX without python-docx or python-pptx?"
> **Answer**: Modern Microsoft Office files (`.docx`, `.pptx`) are standard OOXML packages structured as ZIP archives. Nirvana uses Python's built-in `zipfile` module to extract `word/document.xml` and `ppt/slides/slide*.xml`, inserting paragraph breaks and stripping XML tags via regex and `html.unescape`. This eliminates multi-megabyte dependencies.

#### Q5: "How does Nirvana ensure distractors in AI-generated questions are neither obvious nor synonyms of the answer?"
> **Answer**: Distractors are selected from a **Mid-Similarity Band** ($0.06 \le \text{cosine similarity} \le 0.88$) in the document's key-phrase context space. The engine enforces non-nominal span filtering, rejects options containing or contained within the answer, discards phrases with $>60\%$ word overlap, and dynamically scales magnitudes for numerical items.

#### Q6: "How does the system ensure the AI Virtual Assistant never hallucinates nonexistent courses?"
> **Answer**: The assistant is strictly retrieval-augmented. Before responding, the engine queries the learner's live profile, open gaps, and the course catalogue. In LLM mode, the prompt enforces that the model must synthesize answers exclusively from the injected JSON context. In offline mode, the system uses deterministic natural-language generation templates.

#### Q7: "What happens if the live iGOT Karmayogi connection fails during an operation?"
> **Answer**: The iGOT adapter (`backend/igot.py`) implements automated fallback. If a live API call fails, the adapter immediately serves the cached catalogue, flags the system state as degraded (visible to admins in System & Audit), and queues enrolments locally. The platform remains 100% operational.

#### Q8: "How is training effectiveness measured on the admin dashboard?"
> **Answer**: Nirvana tracks an empirical **Effectiveness Index** ($0–100$) combining course completion rates ($55\%$ weight) and measured pre-test vs. post-test score deltas ($45\%$ weight) from actual official enrolments, highlighting underperforming courses with low completion rates.

#### Q9: "How does the modular architecture and `dev.py` suite improve development speed?"
> **Answer**: Instead of monolithic script architecture, the backend is partitioned into 7 focused Flask Blueprints in `backend/routes/` and 9 focused views in `frontend/js/views/`. The `dev.py` developer suite allows engineers to run and test single subsystems in isolation (e.g., test the AI assistant with `python dev.py assistant`, test document parsing with `python dev.py mcq`, or benchmark GPU latency with `python dev.py llm`) in under 2 seconds without having to boot or interact with the full web server.

#### Q10: "How does Nirvana run on local hardware with zero external API calls or internet?"
> **Answer**: Nirvana natively supports local Ollama inference using `qwen2.5-coder:7b` accelerated by NVIDIA CUDA on local RTX GPUs. Communication occurs over local loopback (`http://localhost:11434`), ensuring 100% data confidentiality for sensitive government files. If Ollama is absent, the deterministic local NLP extraction engine handles question generation, profiling, and recommendation with zero neural dependencies.

#### Q11: "How does the bilingual assessment engine handle English and Hindi?"
> **Answer**: In bilingual mode, prompt instructions require dual-language output with parallel stems and options (`[English] / [हिन्दी]`). In offline mode, the local NLP engine attaches bilingual anchors and cues. The candidate can toggle between English, Hindi, and Bilingual modes at any time.

#### Q12: "How does the official evaluation report and certificate generation work?"
> **Answer**: Upon completing a quiz, the officer can click **"Print / Export Official Evaluation"**. Nirvana renders a dedicated, unstyled popup with clean MoSPI & iGOT/NSSTA headers, candidate details, proficiency verdict, measured competency signals written to the profile, and question breakdown with grounded rationale. It automatically triggers `window.print()` for instant paper printing or digital PDF export with an official evaluation UID.

#### Q13: "How does closed-loop competency feedback update the profile, gaps, and assistant recommendations in real time?"
> **Answer**: When an assessment is submitted, scores are written to the `competency_scores` table in SQLite. The profiler regresses existing levels with the measured score, updating the candidate's active skill gaps and recalculating role readiness. The Virtual Assistant receives these updated gaps in its live context, so recommendations immediately reflect the new quiz results. Client-side cache is cleared on submission so Dashboard and Profile views update instantly without a page reload.

#### Q14: "Why does the assessment engine cap question generation and report sentence limits?"
> **Answer**: To maintain high pedagogical quality and prevent hallucination, the engine caps quiz generation at 25 questions. When processing documents, the sentence segmenter scores genuine informative sentences. If an uploaded document has fewer informative sentences than requested, the engine explicitly reports the sentence count (e.g., 21 usable sentences yielding 17 valid questions) rather than fabricating low-quality questions.

#### Q15: "Can evaluators interact with Nirvana on their own mobile devices during the pitch?"
> **Answer**: Yes. When `Start_Nirvans.bat` or `python run.py --host 0.0.0.0` runs, it binds to all local network interfaces and displays the host machine's LAN IP (e.g., `http://192.168.31.57:5000`). Evaluators connected to the same Wi-Fi router or mobile hotspot can access the full platform on their phones or tablets. Presenters can open `Live_Backend_Monitor.bat` on the laptop to show the judges incoming HTTP requests, AI inference steps, and database transactions streaming live in real time as they click through the mobile interface.

---
*Report compiled automatically from active codebase specifications.*

