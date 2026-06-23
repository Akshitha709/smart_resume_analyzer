@echo off
title Smart Resume Analyzer - ALL LINKS
color 0E
cd /d "%~dp0"

echo.
echo ============================================================
echo   SMART RESUME ANALYZER - STARTING ALL LINKS
echo ============================================================
echo.

:: Get local IP
set LOCAL_IP=192.168.31.54
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /c:"IPv4"') do (
    set LOCAL_IP=%%a
    goto :gotip
)
:gotip
set LOCAL_IP=%LOCAL_IP: =%

:: Start Flask if not running
curl -s http://127.0.0.1:5000 >nul 2>&1
if errorlevel 1 (
    echo [1/2] Starting Flask server...
    start "Flask Server - DO NOT CLOSE" cmd /k "cd /d %~dp0 && venv\Scripts\python app.py"
    timeout /t 6 /nobreak >nul
) else (
    echo [1/2] Flask already running.
)

:: Save local links
(
echo ============================================================
echo   SMART RESUME ANALYZER - YOUR LINKS
echo   Save this file. Share links with others.
echo ============================================================
echo.
echo LINK 1 - THIS LAPTOP ONLY
echo   http://127.0.0.1:5000
echo.
echo LINK 2 - SAME WiFi ^(phone, other laptop, tablet^)
echo   Phone and laptop must use SAME WiFi network
echo   http://%LOCAL_IP%:5000
echo.
echo LINK 3 - ONLINE ^(anywhere in world^)
echo   Creating now... see below in 30 seconds
echo   Works on any phone/laptop with internet
echo   Stops when you close this window or shut down PC
echo.
echo ============================================================
echo   IMPORTANT
echo ============================================================
echo - Keep Flask window OPEN
echo - Keep THIS window OPEN for online link
echo - For 24/7 permanent link: deploy on Render.com
echo ============================================================
) > "%~dp0MY_LINKS.txt"

echo.
echo ============================================================
echo   YOUR LINKS ARE READY
echo ============================================================
echo.
echo  LAPTOP (this PC):
echo    http://127.0.0.1:5000
echo.
echo  SAME WiFi - Phone / Other Laptop:
echo    http://%LOCAL_IP%:5000
echo.
echo  Links saved to: MY_LINKS.txt
echo.
echo ============================================================
echo [2/2] Creating ONLINE link for anywhere access...
echo       Wait 20-30 seconds for the public URL...
echo ============================================================
echo.

:: Start tunnel and capture URL with PowerShell
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0get_online_link.ps1" "%LOCAL_IP%"

pause
