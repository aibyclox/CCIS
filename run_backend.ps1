# CCIS Backend Startup Script
Write-Host "===================================================" -ForegroundColor Cyan
Write-Host "Starting CCIS Backend (FastAPI + Uvicorn) on http://127.0.0.1:8000" -ForegroundColor Cyan
Write-Host "===================================================" -ForegroundColor Cyan
$env:PYTHONPATH = "backend"
& ".\.venv\Scripts\python.exe" -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload

