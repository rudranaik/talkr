@echo off
REM Simple launcher for Talkr on Windows
REM Double-click this file to run Talkr

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo Virtual environment not found!
    echo Please run install_windows.bat first
    pause
    exit /b 1
)

REM Activate virtual environment and run Talkr
call venv\Scripts\activate.bat
python talkr_app_windows.py

REM Keep window open if there's an error
if errorlevel 1 pause
