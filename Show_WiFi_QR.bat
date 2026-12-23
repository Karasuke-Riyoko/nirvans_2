@echo off
title Nirvana - Mobile Wi-Fi Access ^& QR Code
setlocal

set "SCRIPT_DIR=%~dp0"
cd /d "%SCRIPT_DIR%"

if exist "%SCRIPT_DIR%nirvans\run.py" (
    set "RUN_DIR=%SCRIPT_DIR%nirvans"
) else (
    set "RUN_DIR=%SCRIPT_DIR%."
)

echo.
echo ======================================================================
echo   N I R V A N A   -   M O B I L E   /   W I - F I   A C C E S S
echo   AI Skill Intelligence Platform (MoSPI DIID - Team Nirvans)
echo ======================================================================
echo.

:: Generate or refresh QR code (writes WIFI_QR_CODE.png)
python "%RUN_DIR%\tools\make_wifi_qr.py"

echo.
echo  Opening QR Code Image...
if exist "WIFI_QR_CODE.png" (
    start "" "WIFI_QR_CODE.png"
) else (
    echo  Could not find WIFI_QR_CODE.png. Run Start_Nirvans.bat first!
)

echo.
echo  Instructions for Evaluators / Judges:
echo   1. Connect your phone or tablet to the SAME Wi-Fi router or Hotspot.
echo   2. Scan the QR code image with your camera.
echo   3. Experience Nirvana live on your mobile device!
echo.
echo ======================================================================
echo.
pause
