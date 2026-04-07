@echo off
REM Simple startup script for Windows
REM This starts the backend and opens the frontend

echo.
echo ========================================
echo   Ticket Classification - Quick Start
echo ========================================
echo.

echo [1/3] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found. Please install Python 3.8+
    pause
    exit /b 1
)
echo OK: Python installed

echo.
echo [2/3] Starting FastAPI backend...
echo Listening on http://127.0.0.1:8000
echo Press Ctrl+C to stop the server
echo.

REM Start backend in a new window
start cmd /k "python -m uvicorn src.app:app --reload --host 127.0.0.1 --port 8000"

timeout /t 3

echo.
echo [3/3] Opening frontend in browser...
start "" index.html

echo.
echo ========================================
echo   Setup Complete!
echo ========================================
echo.
echo Backend:  http://127.0.0.1:8000
echo Frontend: Opening in default browser
echo.
echo Tip: Test with "System is down" or "Urgent issue"
echo.
pause
