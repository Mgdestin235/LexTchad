@echo off
title LexTchad
cd /d "%~dp0"

set "PY=%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
if not exist "%PY%" set "PY=python"

"%PY%" -m streamlit run app.py --server.port 8502 --server.headless true --browser.gatherUsageStats false
pause
