@echo off
echo ===================================================
echo Starting CCIS Backend (FastAPI + Uvicorn)
echo ===================================================
set PYTHONPATH=backend
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
pause

