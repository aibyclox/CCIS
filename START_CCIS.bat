@echo off
title Cognitive Cyber Immune System (CCIS) Launcher
color 0b
echo =======================================================================
echo          COGNITIVE CYBER IMMUNE SYSTEM (CCIS) LAUNCHER
echo =======================================================================
echo.
echo [1/2] Starting CCIS Backend (FastAPI on http://127.0.0.1:8000)...
start "CCIS Backend API" cmd /k "set PYTHONPATH=backend && .\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload"

echo [2/2] Starting CCIS Frontend (React + Vite on http://localhost:5173)...
start "CCIS Frontend UI" cmd /k "cd frontend && npm.cmd run dev"

echo.
echo Both servers have been launched!
echo Opening CCIS Dashboard in your browser...
timeout /t 3 /nobreak >nul
start http://localhost:5173
echo.
echo Application is now running at: http://localhost:5173
echo =======================================================================

