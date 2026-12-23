@echo off
title Nirvans - Live Backend Server ^& Request Monitor
color 0B

echo ====================================================================
echo      N I R V A N S   -   L I V E   B A C K E N D   M O N I T O R
echo ====================================================================
echo.
echo  [*] Starting backend server in console monitoring mode...
echo  [*] No browser will be opened on this laptop.
echo.

set "SCRIPT_DIR=%~dp0"
if exist "%SCRIPT_DIR%nirvans\run.py" (
    cd /d "%SCRIPT_DIR%nirvans"
) else (
    cd /d "%SCRIPT_DIR%"
)

:: Start Ollama in background if available
curl -s http://localhost:11434 >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    if exist "%LOCALAPPDATA%\Programs\Ollama\ollama.exe" (
        echo [*] Starting Ollama local server...
        start /B "" "%LOCALAPPDATA%\Programs\Ollama\ollama.exe" serve >nul 2>&1
        timeout /t 2 /nobreak >nul
    )
)

echo.
echo [*] Server is now listening. Watch incoming phone ^& client requests below:
echo.
python run.py --host 0.0.0.0 --no-browser
pause
