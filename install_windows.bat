@echo off
REM Talkr Installation Script for Windows
REM This script automates the installation process for non-technical users

setlocal EnableDelayedExpansion

echo.
echo ==========================================
echo     Talkr Installation Script
echo ==========================================
echo.

REM Check if running on Windows
ver | findstr /i "Windows" > nul
if errorlevel 1 (
    echo [ERROR] This script is for Windows only
    echo         Please use the appropriate installation guide for your OS
    pause
    exit /b 1
)

echo [INFO] Checking prerequisites...
echo.

REM Check Python
python --version > nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed
    echo.
    echo Please install Python 3.8 or later:
    echo   Download from: https://www.python.org/downloads/
    echo.
    echo IMPORTANT: During installation, check the box that says
    echo "Add Python to PATH"
    echo.
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo [OK] Python !PYTHON_VERSION! found
echo.

REM Check pip
pip --version > nul 2>&1
if errorlevel 1 (
    echo [ERROR] pip is not installed
    echo.
    echo Pip should come with Python. Try reinstalling Python.
    pause
    exit /b 1
)

echo [OK] pip found
echo.

echo [INFO] Setting up Python environment...
echo.

REM Create virtual environment
if exist "venv" (
    echo [WARNING] Virtual environment already exists
    set /p RECREATE="Remove and recreate? (y/n): "
    if /i "!RECREATE!"=="y" (
        echo Removing old virtual environment...
        rmdir /s /q venv
        echo Creating new virtual environment...
        python -m venv venv
    )
) else (
    echo Creating virtual environment...
    python -m venv venv
)

echo [OK] Virtual environment ready
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

if errorlevel 1 (
    echo [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)

REM Upgrade pip
echo.
echo Upgrading pip...
python -m pip install --upgrade pip --quiet

REM Install pipwin for PyAudio
echo.
echo [INFO] Installing PyAudio helper (pipwin)...
pip install pipwin --quiet

REM Install PyAudio using pipwin
echo.
echo [INFO] Installing PyAudio...
echo This may take a few minutes...
pipwin install pyaudio

REM Install other dependencies
echo.
echo [INFO] Installing Python dependencies...
echo This may take a few minutes...
echo.

pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo [ERROR] Failed to install dependencies
    echo.
    echo Try running manually:
    echo   1. cd %CD%
    echo   2. venv\Scripts\activate
    echo   3. pip install -r requirements.txt
    echo.
    pause
    exit /b 1
)

echo.
echo [OK] All dependencies installed
echo.

echo ==========================================
echo    Installation Complete!
echo ==========================================
echo.
echo Next steps:
echo.
echo 1. Get your free Groq API key:
echo    - Visit: https://console.groq.com
echo    - Sign up and create an API key
echo.
echo 2. Launch Talkr:
echo    - Double-click: run_talkr_windows.bat
echo    - Or run: python talkr_app_windows.py
echo.
echo 3. Enter your API key in the settings dialog
echo.
echo 4. Look for the microphone icon in your system tray!
echo.
echo ==========================================
echo.

REM Ask if user wants to launch now
set /p LAUNCH="Would you like to launch Talkr now? (y/n): "
if /i "!LAUNCH!"=="y" (
    echo.
    echo Launching Talkr...
    echo.
    python talkr_app_windows.py
) else (
    echo.
    echo You can launch Talkr anytime with:
    echo   cd %CD%
    echo   venv\Scripts\activate
    echo   python talkr_app_windows.py
    echo.
    echo Or simply double-click: run_talkr_windows.bat
    echo.
)

pause
