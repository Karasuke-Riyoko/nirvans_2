@echo off
set "SCRIPT_DIR=%~dp0"
cd /d "%SCRIPT_DIR%"

if exist "%SCRIPT_DIR%nirvans\Setup_Nirvans.bat" (
    call "%SCRIPT_DIR%nirvans\Setup_Nirvans.bat"
) else if exist "%SCRIPT_DIR%Setup_Nirvans.bat" (
    call "%SCRIPT_DIR%Setup_Nirvans.bat"
) else (
    echo [ERROR] Could not locate Nirvana setup files in "%SCRIPT_DIR%".
    pause
)
