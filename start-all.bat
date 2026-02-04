@echo off
echo ========================================
echo Ransomware Detector - Quick Start
echo ========================================
echo.
echo Starting services...
echo.

REM Get the repo root directory
cd /d %~dp0

REM Terminal 1: Start detector
echo [1/3] Starting Ransomware Detector...
start "Detector" cmd /k "python main.py"

REM Wait a moment
timeout /t 2 /nobreak

REM Terminal 2: Start log server
echo [2/3] Starting Log Server (http://localhost:5000/logs)...
start "Log Server" cmd /k "python log_server.py"

REM Wait a moment
timeout /t 2 /nobreak

REM Terminal 3: Start frontend
echo [3/3] Starting Frontend Dashboard (http://localhost:3000)...
start "Frontend" cmd /k "cd frontend-dashboard && npm run dev"

timeout /t 3 /nobreak

echo.
echo ========================================
echo All services started!
echo ========================================
echo.
echo Dashboard:   http://localhost:3000
echo Log API:     http://localhost:5000/logs
echo.
echo To simulate an attack, run in another terminal:
echo   cd test_files
echo   python simulate_attack.py
echo.
echo Close any terminal window to stop that service.
echo.
