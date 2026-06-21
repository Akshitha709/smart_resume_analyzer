@echo off
title Open on Phone - Smart Resume Analyzer
cd /d "%~dp0"

echo Starting Flask server...
start "Flask" cmd /k "venv\Scripts\python app.py"
timeout /t 4 /nobreak >nul

echo.
echo ================================================
echo   OPEN ON YOUR PHONE (same WiFi as laptop)
echo ================================================
echo.

for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /c:"IPv4"') do (
    set IP=%%a
    goto :found
)
:found
set IP=%IP: =%

echo 1. Connect phone to SAME WiFi as this laptop
echo 2. Open phone browser and type:
echo.
echo    http://%IP%:5000
echo.
echo ================================================
echo.
echo Also works on this laptop: http://127.0.0.1:5000
echo.
echo Keep the Flask window OPEN while using on phone.
echo.
pause
