# Quick Start Script for NPA Chatbot (Windows PowerShell)

Write-Host "🚀 Starting NPA AI Chatbot..." -ForegroundColor Green
Write-Host ""

# Check if .env exists
if (-Not (Test-Path "backend\.env")) {
    Write-Host "⚠️  .env file not found!" -ForegroundColor Yellow
    Write-Host "Please create backend\.env from backend\.env.example and add your OpenAI API key" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Press Enter to continue anyway or Ctrl+C to exit"
}

# Function to start a process in a new window
function Start-InNewWindow {
    param (
        [string]$Title,
        [string]$Command,
        [string]$WorkingDirectory
    )
    
    Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$WorkingDirectory'; Write-Host '=== $Title ===' -ForegroundColor Cyan; $Command"
}

Write-Host "📦 Starting Backend (Port 8000)..." -ForegroundColor Cyan
Start-InNewWindow -Title "NPA Backend" -Command ".\venv\Scripts\Activate.ps1; python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000" -WorkingDirectory "$PSScriptRoot\backend"

Start-Sleep -Seconds 2

Write-Host "📦 Starting ERP Mock (Port 5001)..." -ForegroundColor Cyan
Start-InNewWindow -Title "NPA ERP Mock" -Command ".\venv\Scripts\Activate.ps1; python app.py" -WorkingDirectory "$PSScriptRoot\erp-mock"

Start-Sleep -Seconds 2

Write-Host "📦 Starting Frontend (Port 3000)..." -ForegroundColor Cyan
Start-InNewWindow -Title "NPA Frontend" -Command "npm run dev" -WorkingDirectory "$PSScriptRoot\frontend"

Start-Sleep -Seconds 3

Write-Host ""
Write-Host "✅ All services started!" -ForegroundColor Green
Write-Host ""
Write-Host "🌐 Open your browser to: http://localhost:3000" -ForegroundColor Yellow
Write-Host ""
Write-Host "📊 Service URLs:" -ForegroundColor Cyan
Write-Host "  - Frontend:  http://localhost:3000" -ForegroundColor White
Write-Host "  - Backend:   http://localhost:8000" -ForegroundColor White
Write-Host "  - ERP Mock:  http://localhost:5001" -ForegroundColor White
Write-Host ""
Write-Host "Press Ctrl+C in each window to stop services" -ForegroundColor Gray
