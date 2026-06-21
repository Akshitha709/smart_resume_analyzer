@echo off
title Push to GitHub
cd /d "%~dp0"

echo.
echo === Smart Resume Analyzer - Push to GitHub ===
echo Repo: https://github.com/Akshita709/smart_resume_underscored_plus
echo.

git add .
git status

set /p MSG="Commit message (or press Enter for default): "
if "%MSG%"=="" set MSG=Update project files

git commit -m "%MSG%"
if errorlevel 1 (
    echo No new changes to commit, trying push anyway...
)

git push origin master
if errorlevel 1 (
    echo.
    echo PUSH FAILED - You may need to sign in to GitHub.
    echo Use Personal Access Token as password. See GITHUB_AND_PHONE.md
    pause
    exit /b 1
)

echo.
echo SUCCESS! Code pushed to GitHub.
echo View at: https://github.com/Akshita709/smart_resume_underscored_plus
pause
