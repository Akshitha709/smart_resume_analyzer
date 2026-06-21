@echo off
title Connect to GitHub and Push
cd /d "%~dp0"
color 0B

echo.
echo ================================================
echo   CONNECT LOCAL PROJECT TO GITHUB
echo ================================================
echo.
echo Your files are ready. Follow these steps ONCE:
echo.
echo STEP 1 - Create repo on GitHub (browser should open)
echo   - Repository name: smart_resume_analyzer
echo   - Set to PUBLIC
echo   - Do NOT add README (you already have files)
echo   - Click Create repository
echo.
echo STEP 2 - Enter your GitHub username below
echo   (Example: Akshita709)
echo.
set /p GHUSER="GitHub username: "
if "%GHUSER%"=="" set GHUSER=Akshita709

set REPO=smart_resume_analyzer
set /p REPOIN="Repository name [%REPO%]: "
if not "%REPOIN%"=="" set REPO=%REPOIN%

echo.
echo Connecting to: https://github.com/%GHUSER%/%REPO%.git
git remote remove origin 2>nul
git remote add origin https://github.com/%GHUSER%/%REPO%.git
git branch -M main

echo.
echo STEP 3 - Pushing code...
echo If asked for password, use a Personal Access Token (not GitHub password)
echo Create token: GitHub - Settings - Developer settings - Personal access tokens
echo.
git push -u origin main

if errorlevel 1 (
    echo.
    echo ----------------------------------------
    echo PUSH FAILED - Common fixes:
    echo 1. Create the empty repo on GitHub first
    echo 2. Use correct username
    echo 3. Sign in with Personal Access Token as password
    echo ----------------------------------------
    pause
    exit /b 1
)

echo.
echo ================================================
echo SUCCESS!
echo Your code is on GitHub:
echo https://github.com/%GHUSER%/%REPO%
echo ================================================
pause
