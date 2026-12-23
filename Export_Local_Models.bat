@echo off
set "SCRIPT_DIR=%~dp0"
cd /d "%SCRIPT_DIR%"

if exist "%SCRIPT_DIR%nirvans\Export_Local_Models.bat" (
    call "%SCRIPT_DIR%nirvans\Export_Local_Models.bat"
) else (
    echo [ERROR] Could not locate Export_Local_Models.bat in "%SCRIPT_DIR%nirvans\".
    pause
)
