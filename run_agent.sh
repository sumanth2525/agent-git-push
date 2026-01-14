#!/bin/bash

echo "========================================"
echo "AI Project Agent - GitHub Push System"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.7+ and try again"
    exit 1
fi

# Check if dependencies are installed
python3 -c "import requests, git" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Installing dependencies..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to install dependencies"
        exit 1
    fi
fi

# Check if config exists
if [ ! -f config.json ]; then
    echo "Configuration file not found!"
    echo "Running setup wizard..."
    python3 setup.py
    echo ""
fi

# Run the agent
echo "Starting agent..."
echo ""
python3 project_agent.py "$@"

