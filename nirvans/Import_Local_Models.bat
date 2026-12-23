@echo off
setlocal enabledelayedexpansion
title Import Local LLM Models & Platform Data - 100% Offline Restore

color 0B
echo.
echo  ================================================================
echo     N I R V A N S   -   O F F L I N E   I M P O R T E R
echo     Restores all models & data to this PC (Zero-Internet Ready)
echo  ================================================================
echo.

set "SCRIPT_DIR=%~dp0"
set "BACKUP_DIR="

:: Check potential backup locations
if exist "%SCRIPT_DIR%offline_llm_backup" set "BACKUP_DIR=%SCRIPT_DIR%offline_llm_backup"
if not defined BACKUP_DIR if exist "%SCRIPT_DIR%..\offline_llm_backup" set "BACKUP_DIR=%SCRIPT_DIR%..\offline_llm_backup"
if not defined BACKUP_DIR if exist "%SCRIPT_DIR%nirvans\offline_llm_backup" set "BACKUP_DIR=%SCRIPT_DIR%nirvans\offline_llm_backup"

if not defined BACKUP_DIR (
    echo  [ERROR] Cannot find "offline_llm_backup" directory!
    echo  Please ensure the "offline_llm_backup" folder from your USB drive
    echo  is copied alongside this script.
    echo.
    pause
    exit /b 1
)

echo  [*] Found offline backup at:
echo      %BACKUP_DIR%
echo.

:: Detect destination for models
if defined OLLAMA_MODELS (
    set "TARGET_MODELS=%OLLAMA_MODELS%"
) else (
    set "TARGET_MODELS=%USERPROFILE%\.ollama\models"
)

:: 1. Install Ollama if not already installed
echo  [1/3] Checking Ollama installation...
ollama --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    if exist "%BACKUP_DIR%\OllamaSetup.exe" (
        echo        Ollama not detected. Installing from offline installer...
        start /wait "" "%BACKUP_DIR%\OllamaSetup.exe" /SILENT
        echo        Ollama installation completed [OK]
    ) else (
        echo        [NOTE] Ollama CLI not detected on system PATH.
        echo        If not installed, please run Ollama installer.
    )
) else (
    echo        Ollama detected on system [OK]
)
echo.

:: 2. Restore database if present in backup
echo  [2/3] Checking platform database...
if exist "%BACKUP_DIR%\database\nirvans.db" (
    echo        Found saved Nirvans database in backup.
    if exist "%SCRIPT_DIR%instance" (
        copy /Y "%BACKUP_DIR%\database\nirvans.db" "%SCRIPT_DIR%instance\nirvans.db" >nul
        echo        Database restored to instance\nirvans.db [OK]
    ) else if exist "%SCRIPT_DIR%..\instance" (
        copy /Y "%BACKUP_DIR%\database\nirvans.db" "%SCRIPT_DIR%..\instance\nirvans.db" >nul
        echo        Database restored to ..\instance\nirvans.db [OK]
    ) else (
        mkdir "%SCRIPT_DIR%instance" >nul 2>&1
        copy /Y "%BACKUP_DIR%\database\nirvans.db" "%SCRIPT_DIR%instance\nirvans.db" >nul
        echo        Created instance directory and restored database [OK]
    )
) else (
    echo        [INFO] No database backup found; database will seed automatically on first run.
)
echo.

:: 3. Restore models
echo  [3/3] Restoring local model weights...
echo        Target: %TARGET_MODELS%
if not exist "%TARGET_MODELS%" mkdir "%TARGET_MODELS%"

if exist "%BACKUP_DIR%\models" (
    robocopy "%BACKUP_DIR%\models" "%TARGET_MODELS%" /E /MT:8 /R:2 /W:1 /NP /NFL /NDL
    echo        Model weights restored [OK]
) else (
    echo        [INFO] No models directory found in backup.
)

echo.
echo  ================================================================
echo   IMPORT COMPLETE! Everything is restored and offline-ready.
echo  ================================================================
echo.
echo  Login Credentials:
echo    • Learner : Riyoko Karasuke (learner@mospi.gov.in / learner123)
echo    • Admin   : Saksham Mittal  (admin@mospi.gov.in  / admin123)
echo.
echo  Start the platform by running Start_Nirvans.bat
echo.
pause
