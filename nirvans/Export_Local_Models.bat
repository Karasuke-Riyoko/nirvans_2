@echo off
setlocal enabledelayedexpansion
title Export Local LLM Models & Platform Data - 100% Offline Backup

color 0A
echo.
echo  ================================================================
echo     N I R V A N S   -   O F F L I N E   E X P O R T E R
echo     Creates a 100% Offline Pen-Drive Backup (Zero-Internet Ready)
echo  ================================================================
echo.

:: Detect models path
if defined OLLAMA_MODELS (
    set "SOURCE_MODELS=%OLLAMA_MODELS%"
) else (
    set "SOURCE_MODELS=%USERPROFILE%\.ollama\models"
)

:: Set target directory in project root
set "SCRIPT_DIR=%~dp0"
if exist "%SCRIPT_DIR%..\Start_Nirvans.bat" (
    set "TARGET_DIR=%SCRIPT_DIR%..\offline_llm_backup"
) else if exist "%SCRIPT_DIR%nirvans\run.py" (
    set "TARGET_DIR=%SCRIPT_DIR%offline_llm_backup"
) else (
    set "TARGET_DIR=%SCRIPT_DIR%offline_llm_backup"
)

if not exist "%SOURCE_MODELS%" (
    echo  [WARNING] No Ollama models found at %SOURCE_MODELS%
    echo  If Ollama is stored elsewhere, set OLLAMA_MODELS before running.
    echo.
)

echo  [*] Target offline backup directory:
echo      %TARGET_DIR%
echo.

if not exist "%TARGET_DIR%" mkdir "%TARGET_DIR%"
if not exist "%TARGET_DIR%\database" mkdir "%TARGET_DIR%\database"

:: 1. Copy Ollama installer if found
echo  [1/3] Searching for OllamaSetup.exe installer...
set "FOUND_INSTALLER="
if exist "%TEMP%\OllamaSetup.exe" set "FOUND_INSTALLER=%TEMP%\OllamaSetup.exe"
if not defined FOUND_INSTALLER if exist "%USERPROFILE%\Downloads\OllamaSetup.exe" set "FOUND_INSTALLER=%USERPROFILE%\Downloads\OllamaSetup.exe"
if not defined FOUND_INSTALLER if exist "%SCRIPT_DIR%OllamaSetup.exe" set "FOUND_INSTALLER=%SCRIPT_DIR%OllamaSetup.exe"
if not defined FOUND_INSTALLER if exist "%SCRIPT_DIR%..\OllamaSetup.exe" set "FOUND_INSTALLER=%SCRIPT_DIR%..\OllamaSetup.exe"

if defined FOUND_INSTALLER (
    echo        Found: %FOUND_INSTALLER%
    copy /Y "%FOUND_INSTALLER%" "%TARGET_DIR%\OllamaSetup.exe" >nul
    echo        Ollama installer backed up [OK]
) else (
    echo        [INFO] No OllamaSetup.exe found locally (can be added manually if needed).
)
echo.

:: 2. Export Database (Preserving accounts: Riyoko Karasuke & Saksham Mittal)
echo  [2/3] Backing up Nirvans database (accounts, competencies, assessment records)...
if exist "%SCRIPT_DIR%instance\nirvans.db" (
    copy /Y "%SCRIPT_DIR%instance\nirvans.db" "%TARGET_DIR%\database\nirvans.db" >nul
    echo        Database backed up to backup\database\nirvans.db [OK]
) else if exist "%SCRIPT_DIR%..\instance\nirvans.db" (
    copy /Y "%SCRIPT_DIR%..\instance\nirvans.db" "%TARGET_DIR%\database\nirvans.db" >nul
    echo        Database backed up to backup\database\nirvans.db [OK]
) else (
    echo        [INFO] Database will be seeded fresh on target machine.
)
echo.

:: 3. Copy model weights
echo  [3/3] Copying local model weights (this might take a few minutes)...
if exist "%SOURCE_MODELS%" (
    echo        From: %SOURCE_MODELS%
    echo        To  : %TARGET_DIR%\models
    robocopy "%SOURCE_MODELS%" "%TARGET_DIR%\models" /E /MT:8 /R:2 /W:1 /NP /NFL /NDL
    echo        Model weights copied [OK]
) else (
    echo        [SKIP] Source model directory not present.
)

echo.
echo  ================================================================
echo   EXPORT COMPLETE! 
echo   Backup created at:
echo   %TARGET_DIR%
echo.
echo   You can now copy the "offline_llm_backup" folder (or the whole
echo   project) to your pen drive / USB disk for plug-and-play setup.
echo  ================================================================
echo.
pause
