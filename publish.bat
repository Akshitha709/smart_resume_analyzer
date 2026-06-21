@echo off
echo Starting Smart Resume Analyzer...
cd /d "%~dp0"

start "Flask Server" cmd /k "venv\Scripts\python app.py"
timeout /t 5 /nobreak >nul

echo.
echo Creating public link (keep this window open)...
echo.
npx -y cloudflared tunnel --url http://127.0.0.1:5000
