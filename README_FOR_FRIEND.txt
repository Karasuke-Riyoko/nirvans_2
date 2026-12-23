================================================================================
  NIRVANA (SIH 2026 - MoSPI DIID) · QUICKSTART GUIDE FOR TEAMMATE / FRIEND
================================================================================

Welcome! This package has everything you need to run Nirvana on your laptop.

--------------------------------------------------------------------------------
STEP 1: INSTALL PYTHON (If you don't already have it)
--------------------------------------------------------------------------------
1. Go to: https://www.python.org/downloads/
2. Download Python 3.10, 3.11, 3.12, or 3.14 (Windows 64-bit installer).
3. *** CRITICAL STEP ***:
   On the very first installer screen, CHECK THE BOX:
   [X] "Add python.exe to PATH"   <--- DO NOT MISS THIS!
4. Click "Install Now".

--------------------------------------------------------------------------------
STEP 2: RUN 1-CLICK SETUP
--------------------------------------------------------------------------------
Double-click:
   Setup_Nirvans.bat

This will automatically:
- Detect your Python installation.
- Install all required libraries (Flask, scikit-learn, numpy, pypdf) offline.
- Initialize the MoSPI database with 72 synthetic officials and 45 competencies.
- Create a "Start Nirvana" shortcut on your Desktop!

--------------------------------------------------------------------------------
STEP 3: START NIRVANA
--------------------------------------------------------------------------------
Double-click:
   Start_Nirvans.bat

When prompted, choose your AI Engine:
   [1] Cloud AI (Gemini Flash)  - Fast, bilingual (Uses pre-configured key in .env)
   [2] Local LLM (Ollama GPU)   - Uses local qwen2.5-coder:7b (See Step 4 below)
   [3] Local NLP (Offline)      - 100% offline rule-based engine (Zero setup, runs on any laptop CPU!)

The platform will automatically open in your browser at:
   http://localhost:5000

--------------------------------------------------------------------------------
STEP 4: RESTORING LOCAL OLLAMA MODELS (Optional - For Option 2 GPU)
--------------------------------------------------------------------------------
If you want to run the local Ollama LLM offline on your GPU:
1. Install Ollama from https://ollama.com
2. Double-click:
   Import_Local_Models.bat
   This will automatically copy the bundled model weights into your system!
3. Launch Start_Nirvans.bat and choose Option 2.

--------------------------------------------------------------------------------
DEMO LOGIN ACCOUNTS
--------------------------------------------------------------------------------
Learner (Senior Statistical Officer):
   Email:    learner@mospi.gov.in
   Password: learner123

Administrator (Director - Statistics):
   Email:    admin@mospi.gov.in
   Password: admin123

For detailed documentation, open:
   HOW_TO_TRANSFER_TO_ANOTHER_PC.md
   NIRVANS_SYSTEM_REPORT.md
================================================================================
