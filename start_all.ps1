Write-Host "=====================================================================" -ForegroundColor Cyan
Write-Host " FRIDGECHEF AI — LOCAL DEMONSTRATION LAUNCHER" -ForegroundColor Green
Write-Host "=====================================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Starting Backend API and Frontend UI in separate windows..." -ForegroundColor Yellow

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

Start-Process cmd.exe -ArgumentList "/k `"$scriptDir\start_backend.bat`""
Start-Sleep -Seconds 4

Start-Process cmd.exe -ArgumentList "/k `"$scriptDir\start_frontend.bat`""
Start-Sleep -Seconds 3

Write-Host "Opening FridgeChef in browser..." -ForegroundColor Green
Start-Process "http://localhost:5173"

Write-Host "=====================================================================" -ForegroundColor Cyan
Write-Host " FridgeChef is running!" -ForegroundColor Green
Write-Host " - Web App: http://localhost:5173"
Write-Host " - API Docs: http://127.0.0.1:8000/docs"
Write-Host "=====================================================================" -ForegroundColor Cyan
