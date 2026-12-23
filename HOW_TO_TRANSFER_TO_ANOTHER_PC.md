# 🚀 Moving Nirvana to Another Laptop / PC (Complete Migration Guide)
> **Team Nirvans · Smart India Hackathon 2026 (MoSPI DIID)**  
> *Zero-headache, plug-and-play migration guide for hackathon presentations, judging, and backup devices.*

---

## 📋 Quick Summary

Nirvana was engineered from Day 1 to be **100% portable**:
- **Zero Node/npm build steps**: Frontend is pure native HTML5/CSS3/JS.
- **Ultra-lean backend**: Uses only 4 Python packages (`Flask`, `scikit-learn`, `numpy`, `pypdf`).
- **Pre-cached offline wheels**: All Python dependencies are already bundled inside `nirvans/wheels/`.
- **Self-contained database**: SQLite database resides directly inside `nirvans/instance/nirvans.db`.

You can move Nirvana to any Windows laptop in **under 3 minutes**!

---

## ⚡ Method 1: Standard Transfer (New Laptop Has Internet) — *Easiest (2 Mins)*

If the new laptop has an active internet connection (Wi-Fi or mobile hotspot):

### Step 1: Copy the Project Folder
Copy the entire `nirvans_2` folder to a USB drive or zip it and send it via Google Drive / AirDrop.  
Extract or paste it anywhere on the new laptop (e.g. `C:\Users\<Name>\Desktop\nirvans_2` or `D:\nirvans_2`).

### Step 2: Install Python (If not already installed)
1. Go to [https://www.python.org/downloads/](https://www.python.org/downloads/)
2. Download Python **3.10, 3.11, 3.12, or 3.14** (64-bit Windows installer).
3. ⚠️ **CRITICAL STEP**: On the very first screen of the Python installer, check the box:  
   **☑️ "Add python.exe to PATH"** *(at the bottom of the installer window)*!
4. Click **"Install Now"** and let it finish.

### Step 3: Run the 1-Click Setup Wizard
Inside the `nirvans_2` folder on the new laptop, double-click:
```cmd
Setup_Nirvans.bat
```
The automated setup wizard will:
1. Detect Python and verify version compatibility.
2. Automatically install dependencies (`Flask`, `scikit-learn`, `numpy`, `pypdf`).
3. Seed the official MoSPI database with 72 synthetic officials, 45 competencies, and 70 courses.
4. Create a **Start Nirvana.lnk** shortcut with the official logo icon directly on your new Desktop!

### Step 4: Start Nirvana!
Double-click **`Start_Nirvans.bat`** (or the Desktop shortcut).  
You will be prompted with the 3-tier engine menu:
- Press **`1`** for **Cloud Gemini AI** (ultra-fast, bilingual, ideal if internet is available).
- Press **`2`** for **Local Ollama GPU** (if the laptop has NVIDIA GPU & Ollama installed).
- Press **`3`** for **Local NLP Engine** (instant, 100% deterministic, zero internet or GPU needed).

The browser will automatically open to `http://localhost:5000`!

---

## 🛡️ Method 2: 100% Offline / Air-Gapped Transfer (Venue Has NO Internet)

If the presentation hall has **no internet** or strict government firewalls:

### 1. Offline Python Libraries Are Already Bundled!
You **do not need internet** to install Python packages. The folder `nirvans/wheels/` already contains all pre-downloaded `.whl` files for Windows 64-bit.
When you run `Setup_Nirvans.bat`, it automatically checks for `wheels/` and executes:
```cmd
pip install --no-index --find-links=wheels -r requirements.txt
```
All packages will be installed locally in seconds with **zero network traffic**.

### 2. Run with Zero-Dependency Local NLP Engine (Option 3)
On the air-gapped laptop, you **do not need Ollama or GPU drivers**.  
When launching `Start_Nirvans.bat`, simply choose:
```text
[3] Local NLP Rule Engine (100% Offline, Rule-Based, Zero Setup)
```
- Starts in **< 0.3 seconds**.
- Parses `.docx`, `.pptx`, `.pdf`, `.txt` natively.
- Mines informative sentences, generates Bloom's taxonomy MCQs, and mid-band distractors using local TF-IDF math.
- Exports publication-ready Word (`.docx`) exam papers and PDF certificates offline.

---

## 🧠 Method 3: Transferring Local Ollama Models (If Using Option 2 GPU)

If the new laptop has a dedicated GPU and you wish to run the local Ollama LLM (`qwen2.5-coder:7b` or `phi4-mini`) without re-downloading 4 GB over the internet:

### On the Source Laptop (Current Machine):
1. Double-click:
   ```cmd
   Export_Local_Models.bat
   ```
2. This script creates an `offline_llm_backup/` folder in the project directory containing:
   - Local model weights from `%USERPROFILE%\.ollama\models`.
   - The current SQLite database (`nirvans.db`) preserving all test evaluations and learner progress.
   - The `OllamaSetup.exe` installer (if found).
3. Copy the `offline_llm_backup` folder to your USB drive alongside `nirvans_2`.

### On the Destination Laptop (New Machine):
1. Copy `offline_llm_backup` into the `nirvans_2` folder.
2. Run `Setup_Nirvans.bat` to configure Python.
3. Double-click:
   ```cmd
   Import_Local_Models.bat
   ```
   This automatically restores the Ollama models and database into the new system.
4. Launch `Start_Nirvans.bat` and choose **`2` (Local Ollama)**!

---

## 💡 Method 4: The Hackathon Pro-Tip (No File Transfer Needed!)

If you have two laptops at the hackathon table (e.g. your primary laptop and a teammate/presenter laptop), you **do not need to copy files to the second laptop at all!**

1. Leave Nirvana running on Laptop 1 via `Start_Nirvans.bat`.
2. Connect both laptops (or your phone/tablet) to the same Wi-Fi network or mobile hotspot.
3. On Laptop 1, notice the console displays:
   ```text
   [*] LAN / Wi-Fi Access : http://192.168.x.x:5000
   ```
4. On Laptop 2 (or the evaluator's smartphone/iPad), simply open the browser to that IP address, or scan **`WIFI_QR_CODE.png`**!
5. **Result**: Both laptops and evaluators can interact with the live platform simultaneously with sub-50ms latency.

---

## 🧹 Pre-Transfer Housekeeping: What to Include / Exclude

When copying or creating a `.zip` file of `nirvans_2`:

| Item / Folder | What to Do | Reason |
|---|---|---|
| `nirvans_2/nirvans/` | **Keep** | Core application code and frontend. |
| `nirvans/wheels/` | **Keep** | Pre-cached offline pip installation packages. |
| `nirvans/instance/nirvans.db` | **Keep** *(Optional)* | Keeps current official profiles, test history & certificates. If deleted, `Setup_Nirvans.bat` regenerates it fresh. |
| `SIH_2026_PRESENTATION_KIT/` | **Keep** | All hackathon slide decks, presenter scripts, and jury briefs. |
| `.last_engine` | **Keep or Delete** | Remembers engine preference (1, 2, or 3). |
| `__pycache__` / `*.pyc` | **Can delete** | Python automatically regenerates compiled bytecode files. |

---

## 🛠️ Troubleshooting on the New Laptop

### 1. "Python is not recognized as an internal or external command"
- **Cause**: Python was installed without checking "Add python.exe to PATH".
- **Fix**: Run the Python installer again from `Downloads`, click **Modify**, check **Add Python to environment variables / PATH**, and finish. Then reopen Command Prompt.

### 2. Windows SmartScreen: "Windows protected your PC"
- **Cause**: Windows flags `.bat` files downloaded from USB/internet on first launch.
- **Fix**: Click **"More info"** $\to$ Click **"Run anyway"**.

### 3. "Port 5000 is already in use"
- **Cause**: Another service (or a previous unclosed instance) is using port 5000.
- **Fix**: Run `python run.py --port 5001` or run:
  ```cmd
  netstat -ano | findstr :5000
  taskkill /F /PID <PID>
  ```

### 4. Visual Verification / Testing
To quickly verify that everything is working on the new machine, open Command Prompt in `nirvans/` and run:
```cmd
python dev.py test
```
All **72 unit and integration tests** will execute and report `OK` in ~45 seconds.

---

## 🔑 Demonstration Accounts

| Role | Officer Name | Email / Username | Password |
|---|---|---|---|
| **Learner (Senior Statistical Officer)** | **Riyoko Karasuke** | `learner@mospi.gov.in` | `learner123` |
| **Administrator (Director - Statistics)** | **Saksham Mittal** | `admin@mospi.gov.in` | `admin123` |
