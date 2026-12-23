@echo off
title Nirvana - AI Skill Intelligence Platform (Team Nirvans)
cd /d "%~dp0"
if exist "%~dp0run.py" (
    cd /d "%~dp0"
) else if exist "%~dp0nirvans\run.py" (
    cd /d "%~dp0nirvans"
)
python run.py %*
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [*] Nirvana server stopped or encountered an error.
    pause
)
