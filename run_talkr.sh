#!/bin/bash

# Talkr Launcher Script
# Simple script to launch Talkr with proper environment

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Change to script directory
cd "$SCRIPT_DIR"

# Activate virtual environment
if [ -d "venv" ]; then
    source venv/bin/activate
else
    echo "❌ Virtual environment not found!"
    echo "   Please run ./install_macos.sh first"
    exit 1
fi

# Launch Talkr
python3 talkr_app.py
