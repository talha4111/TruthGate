@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8

set "PY_EXE=C:\Users\talha\AppData\Local\Python\pythoncore-3.14-64\python.exe"
if not exist "%PY_EXE%" set "PY_EXE=python"

echo ========================================================
echo   TruthGate - Enterprise AI/RAG Quality Gate Dashboard
echo   URL: http://127.0.0.1:8090
echo ========================================================
echo.

start "" cmd /c "timeout /t 2 /nobreak >nul && start http://127.0.0.1:8090"
"%PY_EXE%" -m truthgate.cli serve --host 127.0.0.1 --port 8090
pause
