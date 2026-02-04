#!/usr/bin/env pwsh
# Ransomware Detector - Quick Start Script

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Ransomware Detector - Quick Start" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Starting services..." -ForegroundColor Yellow
Write-Host ""

$repoRoot = $PSScriptRoot

try {
    # Terminal 1: Start detector
    Write-Host "[1/3] Starting Ransomware Detector..." -ForegroundColor Green
    Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$repoRoot'; python main.py" -WindowStyle Normal

    # Wait a moment
    Start-Sleep -Seconds 2

    # Terminal 2: Start log server
    Write-Host "[2/3] Starting Log Server (http://localhost:5000/logs)" -ForegroundColor Green
    Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$repoRoot'; python log_server.py" -WindowStyle Normal

    # Wait a moment
    Start-Sleep -Seconds 2

    # Terminal 3: Start frontend
    Write-Host "[3/3] Starting Frontend Dashboard (http://localhost:3000)" -ForegroundColor Green
    Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$repoRoot\frontend-dashboard'; npm run dev" -WindowStyle Normal

    Start-Sleep -Seconds 3

    Write-Host ""
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "All services started!" -ForegroundColor Cyan
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Dashboard:   " -ForegroundColor White -NoNewline; Write-Host "http://localhost:3000" -ForegroundColor Blue
    Write-Host "Log API:     " -ForegroundColor White -NoNewline; Write-Host "http://localhost:5000/logs" -ForegroundColor Blue
    Write-Host ""
    Write-Host "To simulate an attack, run in another terminal:" -ForegroundColor Yellow
    Write-Host "  cd test_files" -ForegroundColor White
    Write-Host "  python simulate_attack.py" -ForegroundColor White
    Write-Host ""
    Write-Host "Close any terminal window to stop that service." -ForegroundColor Gray
    Write-Host ""
}
catch {
    Write-Host "Error: $_" -ForegroundColor Red
    Read-Host "Press Enter to exit"
}
