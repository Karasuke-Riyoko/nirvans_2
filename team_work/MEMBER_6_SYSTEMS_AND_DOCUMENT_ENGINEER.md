# 🛠️ Member 6: Systems Engineer & Test Architect
### *Team Nirvans · Project Nirvana · Smart India Hackathon 2026 (MoSPI)*

> **Role Overview:** You are the **Lead Systems Architect, Document Engineer & Test Automation Lead**. You built the zero-dependency OpenXML Word (.docx) exam paper generator, architected the comprehensive 72-test verification suite, engineered the Nirvana Developer Suite (`dev.py`), and created the air-gapped USB model migration tools.
> **Difficulty & Preparation:** High / Core Technical. You command low-level file format engineering (OpenXML / ZIP parsing), test automation across 10 subsystems, process orchestration, and production system hardening.

---

## 📌 Your Official Role & Title
* **Official Resume / Pitch Title:** *Systems Architect, Document Engineer & QA Lead*
* **Primary Ownership:** Zero-Dependency OpenXML Engine (`docx_export.py`), 72-Test Verification Suite (`tests/test_platform.py`), Nirvana Developer Suite (`dev.py`), Windows Batch Launchers & Air-Gapped USB Tooling.
* **Speaking Slot:** **Minute 2:20 – 3:05 (Slide 4: Systems Feasibility, Air-Gap Portability & Slide 5: Testing Verification)**.

---

## 🛠️ What You Built & Contributed (Your Project Story)

When anyone asks what you built, here is your exact technical contribution:

1. **Zero-Dependency OpenXML (.docx) Engine (`docx_export.py`)**:
   - Engineered an offline document generator using pure Python standard library `zipfile` and XML string templating—eliminating heavy third-party packages (`python-docx`, `python-pptx`) and Microsoft Office dependencies.
   - Formatted an official Government of India examination layout:
     - Ministry of Statistics and Programme Implementation (MoSPI) & DIID header branding.
     - Candidate metadata table (Officer Name, Designation, Cadre, Division, 70% Benchmark).
     - Official examination instructions block.
     - Numbered questions with Bloom taxonomy tags, difficulty badges, and printable checkboxes `[ ] A. ...`.
     - Automatically appended official Answer Key & Grounded Source Rationale sheet on a separate page.
2. **Automated 72-Test Verification Suite (`tests/test_platform.py`)**:
   - Architected the test suite using Python's standard `unittest` framework to run on any clean machine without extra dependencies.
   - Designed 72 distinct test cases across 10 subsystems:
     - `TestFrameworkIntegrity` (5 tests): Acyclic career ladders, 45 unique competency IDs.
     - `TestSemanticIndex` (3 tests): L2 vector normalization, semantic course search.
     - `TestProfiler` (7 tests): Tenure monotonicity, exponential training decay, tech dampening.
     - `TestGapAnalysis` (5 tests): Gap boundaries, critical priority weighting.
     - `TestRecommender` (7 tests): Submodular deduplication, sequenced staging.
     - `TestAssessmentEngine` (12 tests): Distractor bounds, question formatting, Bloom tags.
     - `TestAssistant` (2 tests): Grounding citations, zero hallucinations.
     - `TestAnalytics` (6 tests): Monotonic forecast trajectories, capacity plans.
     - `TestIGOTAdapter` (2 tests): Live schema normalization, demo catalogue fallback.
     - `TestAPI` (23 tests): RBAC denial auditing, PBKDF2 hashing, security headers.
   - **Achieved a 100% pass rate (72/72 tests passed, Exit Code 0)**.
3. **Nirvana Developer Suite & CLI Tooling (`dev.py` & `tools/`)**:
   - Developed the developer toolbox allowing engineers to test subsystems in complete isolation:
     - `debug_assistant.py`: Interactive terminal chat with the AI Assistant.
     - `debug_analytics.py`: Workforce heatmaps and forecasting inspection.
     - `debug_mcq.py`: Document ingestion and question generation testing.
     - `debug_llm.py`: Ollama GPU latency and tokens/second benchmark.
     - `modularize_views.py`: Decomposed monolithic frontend scripts.
4. **Air-Gapped USB Portability & Multi-Interface Batch Launchers**:
   - Developed `Start_Nirvans.bat` (automated port conflict resolver and dual IP binder).
   - Developed `Export_Local_Models.bat` & `Import_Local_Models.bat` (packages Ollama models to USB for zero-internet venue transfers).
   - Developed `Live_Backend_Monitor.bat` (streams real-time telemetry and API calls for evaluators).
   - Developed `Show_WiFi_QR.bat` & `create_shortcuts.py` (instant QR display and Windows desktop shortcuts).

---

## 🎤 Your Exact Pitch Script (Memorize & Rehearse This)

### **Slide 4 & 5: Systems Engineering, DOCX & Feasibility [2:20 – 3:05]**
*(Speak with calm authority, engineering pride, and crisp pacing)*

> *"Thank you, [Member 5's Name]. Nirvana was engineered to run seamlessly inside real-world, air-gapped government intranets with **only 3 runtime Python packages**: Flask, scikit-learn, and numpy.
> 
> *For offline examination centers, regional academies, and administrative archives, we built a **zero-dependency OpenXML engine** using Python's standard library `zipfile`. It parses uploaded PDFs, DOCX, and PPTX files natively, and in a single click, exports publication-ready Government of India Microsoft Word (`.docx`) exam papers with candidate metadata tables, printable checkboxes, and separate answer key sheets—without requiring Microsoft Office or third-party dependencies.
> 
> *For zero-internet hackathon venues and isolated government facilities, our USB export and import tools allow full offline migration of local LLM models in under 60 seconds.
> 
> *Finally, to prove absolute stability and code quality, Nirvana is backed by an automated **72-test test suite covering all 10 subsystems**—from vector normalization to RBAC access controls—passing with a 100% success rate.
> 
> *Now, let us show you Nirvana working live. Here is our Demo Lead, [Member 3's Name]."*

---

## 🛡️ Your Personal Q&A Defense (Questions You Answer)

### Q1: "How do you parse and generate Microsoft Word (.docx) files without python-docx or MS Office?"
> **Your Winning Answer:**  
> *"Modern Microsoft Office files (`.docx` and `.pptx`) are standard OpenXML specifications packaged as ZIP archives. We use Python's built-in `zipfile` module to extract `document.xml`, parse paragraph nodes using regex and tag-stripping, and generate new Word files by assembling valid OpenXML string templates containing table borders, formatting runs, and paragraph nodes. It operates with zero third-party dependencies, executes in under 0.2 seconds, and generates genuine `.docx` files compatible with any version of Word or LibreOffice."*

### Q2: "How do you prove that Nirvana is tested and production-ready?"
> **Your Winning Answer:**  
> *"In `tests/test_platform.py`, we implemented 72 automated unit and integration tests using Python's standard `unittest` runner. Our tests rigorously verify mathematical vector normalization, profiler experience curves, training half-life recency decay, distractor overlap rejection, submodular deduplication, and full REST API security—including PBKDF2 password hashing, bearer token revocation, and RBAC denial auditing. All 72 tests pass with 100% success rate and zero failures."*

### Q3: "How does the air-gapped USB model transfer work?"
> **Your Winning Answer:**  
> *"We developed `Export_Local_Models.bat` and `Import_Local_Models.bat`. When executed, the exporter scans the local Ollama registry, packages model manifests, layer blobs, and weights into an encrypted archive on a USB drive. On the target destination PC without internet, the importer unpacks the archive directly into Ollama's local manifest cache. The system is ready to perform local GPU inference immediately with zero internet connectivity."*

### Q4: "What is the purpose of the `dev.py` developer suite?"
> **Your Winning Answer:**  
> *"In large systems, booting the entire web server just to test a single algorithm is inefficient. With `dev.py`, engineers can test single subsystems in terminal isolation in under 2 seconds—such as running `python dev.py mcq` to test document parsing, `python dev.py assistant` to test conversational grounding, or `python dev.py llm` to benchmark GPU latency and tokens per second."*

---

## 📄 Your Resume / LinkedIn Bullets

```markdown
- **Systems Architect & Test Lead | Nirvana (SIH 2026)**
  • Engineered a zero-dependency OpenXML engine in pure Python standard library (`zipfile`) generating official MoSPI examination papers in Microsoft Word (.docx) format.
  • Developed an automated 72-test unit and integration test suite across 10 subsystems (profiling, submodular recommendation, RBAC security) achieving 100% pass rate.
  • Built an air-gapped model migration pipeline and modular developer suite (`dev.py`) for offline GPU inference and rapid isolated subsystem benchmarking.
```
