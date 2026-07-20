@echo off
title LexTchad - Mode telephone (Android)
cd /d "%~dp0"

set "PY=%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
if not exist "%PY%" set "PY=python"

"%PY%" telephone_info.py 8502

"%PY%" -m streamlit run app.py --server.port 8502 --server.headless true --server.address 0.0.0.0 --browser.gatherUsageStats false
pause
