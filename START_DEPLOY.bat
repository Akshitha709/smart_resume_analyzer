@echo off
title Smart Resume Analyzer - Easy Deploy
color 0A
echo.
echo ============================================
echo   SMART RESUME ANALYZER - DEPLOY PACKAGE
echo ============================================
echo.
echo NO GITHUB NEEDED. NO PHONE NEEDED.
echo.
echo Your ZIP file is ready at:
echo   %~dp0smart_resume_analyzer_deploy.zip
echo.
echo --------------------------------------------
echo   EASIEST WAY (Replit):
echo --------------------------------------------
echo   1. Open: https://replit.com/signup
echo   2. Sign up with EMAIL only
echo   3. Create Repl - Import from file upload
echo   4. Upload: smart_resume_analyzer_deploy.zip
echo   5. Click RUN - then click DEPLOY/Publish
echo   6. Copy your permanent public link!
echo.
echo --------------------------------------------
echo   LOCAL DEMO (temporary link):
echo --------------------------------------------
echo   Press any key to start local server + public tunnel...
echo   (Link stops when you close this window)
echo.
pause >nul

cd /d "%~dp0"
start "Flask Server" cmd /k "venv\Scripts\python app.py"
timeout /t 5 /nobreak >nul
echo.
echo Creating temporary public link...
npx -y cloudflared tunnel --url http://127.0.0.1:5000
