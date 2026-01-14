@echo off
echo ========================================
echo AI Project Agent - GitHub Push System
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ and try again
    pause
    exit /b 1
)

REM Check if dependencies are installed
python -c "import requests, git" >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
)

REM Check if config exists
if not exist config.json (
    echo Configuration file not found!
    echo Running setup wizard...
    python setup.py
    echo.
)

REM Run the agent
echo Starting agent...
echo.
python project_agent.py %*

pause

