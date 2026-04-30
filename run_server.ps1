# Quickstream Mock API Server - Windows Startup Script

Write-Host "================================" -ForegroundColor Cyan
Write-Host "Quickstream Mock API Server" -ForegroundColor Green
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.7+ from https://www.python.org/" -ForegroundColor Yellow
    exit 1
}

Write-Host "✓ Python detected: $pythonVersion" -ForegroundColor Green

# Check if requirements are installed
Write-Host ""
Write-Host "Checking dependencies..." -ForegroundColor Cyan
$requirements = pip list 2>&1 | Select-String "Flask|Werkzeug"

if ($requirements.Count -lt 2) {
    Write-Host "Installing required packages..." -ForegroundColor Yellow
    pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ Failed to install dependencies" -ForegroundColor Red
        exit 1
    }
}

Write-Host "✓ All dependencies are installed" -ForegroundColor Green

# Get options from user
Write-Host ""
Write-Host "Starting mock server..." -ForegroundColor Cyan
Write-Host ""

$host_choice = Read-Host "Enter host address (default: 127.0.0.1)"
$host_choice = if ($host_choice) { $host_choice } else { "127.0.0.1" }

$port_choice = Read-Host "Enter port number (default: 5000)"
$port_choice = if ($port_choice) { $port_choice } else { "5000" }

Write-Host ""
Write-Host "🚀 Starting server on http://$host_choice:$port_choice" -ForegroundColor Green
Write-Host "📚 API Documentation: http://$host_choice:$port_choice/" -ForegroundColor Cyan
Write-Host "💚 Health Check: http://$host_choice:$port_choice/health" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press CTRL+C to stop the server" -ForegroundColor Yellow
Write-Host ""

# Start the server
python mock_server.py --host $host_choice --port $port_choice

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "❌ Server encountered an error" -ForegroundColor Red
}
