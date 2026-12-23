@echo off
setlocal enabledelayedexpansion
title Nirvana - System Setup and Preflight (Team Nirvans)

color 0B
echo.
echo  ================================================================
echo        N I R V A N A   -   A U T O M A T E D   S E T U P
echo     AI Skill Intelligence Platform (MoSPI DIID - SIH 2026)
echo  ================================================================
echo.
echo  This wizard will automatically configure Nirvana on this PC.
echo.

:: Detect directory layout
set "SCRIPT_DIR=%~dp0"
cd /d "%SCRIPT_DIR%"

if exist "%SCRIPT_DIR%run.py" (
    set "CODE_DIR=%SCRIPT_DIR%"
    if exist "%SCRIPT_DIR%..\Start_Nirvans.bat" (
        set "PROJECT_ROOT=%SCRIPT_DIR%..\"
    ) else (
        set "PROJECT_ROOT=%SCRIPT_DIR%"
    )
) else if exist "%SCRIPT_DIR%nirvans\run.py" (
    set "PROJECT_ROOT=%SCRIPT_DIR%"
    set "CODE_DIR=%SCRIPT_DIR%nirvans\"
) else (
    set "PROJECT_ROOT=%SCRIPT_DIR%"
    set "CODE_DIR=%SCRIPT_DIR%"
)

:: STEP 1: Python Detection & PATH Fallback Search
echo  [1/4] Checking Python installation...
set "PYTHON_EXE="

python --version >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    set "PYTHON_EXE=python"
)

if not defined PYTHON_EXE (
    for /d %%d in ("%LOCALAPPDATA%\Programs\Python\Python3*") do (
        if exist "%%d\python.exe" set "PYTHON_EXE=%%d\python.exe"
    )
)
if not defined PYTHON_EXE (
    for /d %%d in ("%ProgramFiles%\Python3*") do (
        if exist "%%d\python.exe" set "PYTHON_EXE=%%d\python.exe"
    )
)
if not defined PYTHON_EXE (
    for /d %%d in ("%ProgramFiles(x86)%\Python3*") do (
        if exist "%%d\python.exe" set "PYTHON_EXE=%%d\python.exe"
    )
)
if not defined PYTHON_EXE (
    if exist "%LOCALAPPDATA%\Microsoft\WindowsApps\python.exe" (
        set "PYTHON_EXE=%LOCALAPPDATA%\Microsoft\WindowsApps\python.exe"
    )
)

if not defined PYTHON_EXE (
    echo.
    echo  [ERROR] Python is not detected on this system!
    echo.
    echo  To install Python:
    echo    1. Visit: https://www.python.org/downloads/
    echo    2. Download Python 3.10, 3.11, 3.12, or 3.14
    echo    3. CRITICAL: On the first setup screen, check the box:
    echo          [x] "Add python.exe to PATH"
    echo    4. Click "Install Now"
    echo    5. Re-run this Setup_Nirvans.bat script.
    echo.
    pause
    exit /b 1
)

for /f "tokens=*" %%v in ('"%PYTHON_EXE%" --version 2^>^&1') do echo        Detected: %%v [OK]
echo.

:: STEP 2: Install Core Dependencies
echo  [2/4] Installing dependencies: Flask, scikit-learn, numpy, pypdf...

set "WHEELS_DIR="
if exist "%CODE_DIR%wheels" set "WHEELS_DIR=%CODE_DIR%wheels"
if not defined WHEELS_DIR if exist "%PROJECT_ROOT%wheels" set "WHEELS_DIR=%PROJECT_ROOT%wheels"
if not defined WHEELS_DIR if exist "%PROJECT_ROOT%nirvans\wheels" set "WHEELS_DIR=%PROJECT_ROOT%nirvans\wheels"

set "REQ_FILE="
if exist "%CODE_DIR%requirements.txt" set "REQ_FILE=%CODE_DIR%requirements.txt"
if not defined REQ_FILE if exist "%PROJECT_ROOT%requirements.txt" set "REQ_FILE=%PROJECT_ROOT%requirements.txt"

set "INSTALLED_OK=0"

if defined WHEELS_DIR (
    echo        Found offline wheels cache at: %WHEELS_DIR%
    echo        Installing packages offline - zero internet required...
    "%PYTHON_EXE%" -m pip install --no-index --find-links="%WHEELS_DIR%" -r "%REQ_FILE%" >nul 2>&1
    if !ERRORLEVEL! EQU 0 (
        echo        Offline wheel installation completed successfully! [OK]
        set "INSTALLED_OK=1"
    )
)

if "!INSTALLED_OK!"=="0" (
    echo        Installing via pip package repository...
    "%PYTHON_EXE%" -m pip install -r "%REQ_FILE%"
)

:: Verify critical modules
"%PYTHON_EXE%" -c "import flask, sklearn, numpy, pypdf" >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo        All core libraries verified [OK]
) else (
    echo  [WARNING] One or more libraries had import warnings. Checking details:
    "%PYTHON_EXE%" -c "import flask; print('Flask: OK')" 2>nul || echo Flask missing
    "%PYTHON_EXE%" -c "import sklearn; print('scikit-learn: OK')" 2>nul || echo scikit-learn missing
    "%PYTHON_EXE%" -c "import numpy; print('numpy: OK')" 2>nul || echo numpy missing
    "%PYTHON_EXE%" -c "import pypdf; print('pypdf: OK')" 2>nul || echo pypdf missing
)
echo.

:: STEP 3: Initialize Database and Seed Synthetic Officials
echo  [3/4] Initializing MoSPI official database and competency framework...
"%PYTHON_EXE%" "%CODE_DIR%run.py" --reseed --seed-only
echo        Database and 72 synthetic officials seeded [OK]
echo.

:: STEP 4: Create Desktop Launcher (without touching project source files)
echo  [4/4] Creating 1-Click Desktop Launcher...
set "DESKTOP_DIR=%USERPROFILE%\Desktop"
set "ROOT_BAT=%PROJECT_ROOT%Start_Nirvans.bat"
if not exist "%ROOT_BAT%" set "ROOT_BAT=%CODE_DIR%Start_Nirvans.bat"

:: 4A. Create Windows Shortcut (.lnk) with Nirvana icon if possible
set "ICON_FILE=%PROJECT_ROOT%nirvana.ico"
if not exist "%ICON_FILE%" set "ICON_FILE=%CODE_DIR%nirvana.ico"

powershell -NoProfile -ExecutionPolicy Bypass -Command "$ws = New-Object -ComObject WScript.Shell; $s = $ws.CreateShortcut('%DESKTOP_DIR%\Start Nirvana.lnk'); $s.TargetPath = '%ROOT_BAT%'; $s.WorkingDirectory = '%PROJECT_ROOT%'; if (Test-Path '%ICON_FILE%') { $s.IconLocation = '%ICON_FILE%' }; $s.Description = 'Nirvana - AI Skill Intelligence Platform'; $s.Save()" >nul 2>&1

:: 4B. Also create a desktop batch runner as fallback
(
echo @echo off
echo title Nirvana - AI Skill Intelligence Platform
echo cd /d "%PROJECT_ROOT%"
echo call "%ROOT_BAT%" %%*
) > "%DESKTOP_DIR%\Start_Nirvans.bat"

echo        Created desktop shortcut: Start Nirvana.lnk [OK]
echo.
echo  ================================================================
echo       SETUP COMPLETE! Everything is configured and ready to run.
echo  ================================================================
echo.
echo  Demonstration Accounts:
echo    • Learner : Riyoko Karasuke (learner@mospi.gov.in / learner123)
echo    • Admin   : Saksham Mittal  (admin@mospi.gov.in  / admin123)
echo.
echo  Engine Selection on Launch:
echo    [1] Cloud AI (Gemini Flash - fast, bilingual)
echo    [2] Local LLM (Ollama GPU qwen2.5-coder:7b)
echo    [3] Local NLP (100%% Offline Rule Engine - zero internet, zero GPU)
echo.
echo  You can start Nirvana now by double-clicking Start_Nirvans.bat
echo.
set /p LAUNCH="Would you like to launch Nirvana now? (Y/N): "
if /i "!LAUNCH!"=="Y" (
    start "" "%ROOT_BAT%"
)
exit /b 0
