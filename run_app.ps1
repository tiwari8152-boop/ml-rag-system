# ArXiv RAG System: Automation Script
# Purpose: Activates venv and starts both Backend and Frontend in separate windows.

Write-Host "🚀 Starting ArXiv RAG System..." -ForegroundColor Cyan

# 1. Kill existing processes to prevent port conflicts
Write-Host "🧹 Cleaning up existing processes..." -ForegroundColor Yellow
Get-Process python, node -ErrorAction SilentlyContinue | Stop-Process -Force

# 2. Start Backend (FastAPI)
Write-Host "🧠 Starting Backend (FastAPI)..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "$env:PYTHONPATH='.'; .\venv\Scripts\activate; python src/api/main.py"

# 3. Start Frontend (Vite)
Write-Host "🎨 Starting Frontend (Vite)..." -ForegroundColor Green
Set-Location ui
Start-Process powershell -ArgumentList "-NoExit", "-Command", "npm run dev -- --port 3000"

Write-Host "✨ All systems are launching!" -ForegroundColor Cyan
Write-Host "🔗 Backend: http://localhost:8000"
Write-Host "🔗 Frontend: http://localhost:3000"
Write-Host "----------------------------------" -ForegroundColor Gray
