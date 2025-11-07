#!/bin/bash

# Talkr Installation Script for macOS
# This script automates the installation process for non-technical users

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Banner
echo ""
echo "=========================================="
echo "🎙️  Talkr Installation Script"
echo "=========================================="
echo ""

# Check if running on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo -e "${RED}❌ This script is for macOS only${NC}"
    echo "   Please use the appropriate installation guide for your OS"
    exit 1
fi

echo -e "${BLUE}📋 Checking prerequisites...${NC}"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python 3 is not installed${NC}"
    echo ""
    echo "Please install Python 3.8 or later:"
    echo "  Option 1: Download from https://www.python.org/downloads/"
    echo "  Option 2: Install with Homebrew: brew install python"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
echo -e "${GREEN}✅ Python ${PYTHON_VERSION} found${NC}"

# Check Homebrew
if ! command -v brew &> /dev/null; then
    echo -e "${YELLOW}⚠️  Homebrew not found${NC}"
    echo ""
    echo "Homebrew makes it easy to install PortAudio."
    read -p "Would you like to install Homebrew? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "Installing Homebrew..."
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    else
        echo ""
        echo "You'll need to install PortAudio manually."
        echo "Visit: https://www.portaudio.com/"
    fi
else
    echo -e "${GREEN}✅ Homebrew found${NC}"
fi

echo ""
echo -e "${BLUE}📦 Installing system dependencies...${NC}"
echo ""

# Install PortAudio
if command -v brew &> /dev/null; then
    echo "Installing PortAudio..."
    brew install portaudio || echo -e "${YELLOW}⚠️  PortAudio may already be installed${NC}"
    echo -e "${GREEN}✅ PortAudio installed${NC}"
else
    echo -e "${YELLOW}⚠️  Skipping PortAudio installation (Homebrew not available)${NC}"
fi

echo ""
echo -e "${BLUE}🐍 Setting up Python environment...${NC}"
echo ""

# Create virtual environment
if [ -d "venv" ]; then
    echo -e "${YELLOW}⚠️  Virtual environment already exists${NC}"
    read -p "Remove and recreate? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "Removing old virtual environment..."
        rm -rf venv
        echo "Creating new virtual environment..."
        python3 -m venv venv
    fi
else
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

echo -e "${GREEN}✅ Virtual environment ready${NC}"

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "Upgrading pip..."
pip install --upgrade pip --quiet

# Install dependencies
echo ""
echo -e "${BLUE}📚 Installing Python dependencies...${NC}"
echo "This may take a few minutes..."
echo ""

pip install -r requirements.txt

echo ""
echo -e "${GREEN}✅ All dependencies installed${NC}"

# Make talkr_app.py executable
echo ""
echo "Making Talkr executable..."
chmod +x talkr_app.py

echo ""
echo "=========================================="
echo -e "${GREEN}🎉 Installation Complete!${NC}"
echo "=========================================="
echo ""
echo "📝 Next steps:"
echo ""
echo "1. Get your free Groq API key:"
echo "   → Visit: https://console.groq.com"
echo "   → Sign up and create an API key"
echo ""
echo "2. Launch Talkr:"
echo "   → Run: ./run_talkr.sh"
echo "   → Or: python3 talkr_app.py"
echo ""
echo "3. Enter your API key in the settings dialog"
echo ""
echo "4. Look for the 🎙️ icon in your menu bar!"
echo ""
echo "=========================================="
echo ""

# Ask if user wants to launch now
read -p "Would you like to launch Talkr now? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo ""
    echo "Launching Talkr..."
    echo ""
    python3 talkr_app.py
else
    echo ""
    echo "You can launch Talkr anytime with:"
    echo "  cd $(pwd)"
    echo "  source venv/bin/activate"
    echo "  python3 talkr_app.py"
    echo ""
fi
