@echo off
REM Quickstream Mock API Server - Windows Batch Startup Script

cls
echo.
echo ================================
echo Quickstream Mock API Server
echo ================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://www.python.org/
    pause
    exit /b 1
)

echo Python is installed and ready.

REM Check if Flask is installed
pip list 2>nul | find "Flask" >nul
if errorlevel 1 (
    echo.
    echo Installing required packages...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo Error: Failed to install dependencies
        pause
        exit /b 1
    )
)

echo.
echo Dependencies are ready.
echo.
echo Starting Mock Server...
echo.
echo Press CTRL+C to stop the server
echo.

REM Start the server with default settings
python mock_server.py --host 127.0.0.1 --port 5000

pause
