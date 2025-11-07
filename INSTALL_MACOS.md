# 🎙️ Talkr Installation Guide for macOS

**Talkr** is a voice-first desktop copilot that lets you control your Mac with your voice. This guide will help you install and set up Talkr in just a few minutes.

---

## 📋 Prerequisites

Before you begin, make sure you have:

1. **macOS** (10.13 or later)
2. **Python 3.8 or later** (check by running `python3 --version` in Terminal)
3. **Homebrew** (optional but recommended - install from [brew.sh](https://brew.sh))
4. **A Groq API Key** (free - we'll show you how to get one)

---

## 🚀 Quick Installation (Recommended)

### Option 1: Using the Install Script (Easiest)

1. **Open Terminal** (press `Cmd + Space`, type "Terminal", press Enter)

2. **Navigate to the Talkr folder:**
   ```bash
   cd ~/Downloads/talkr
   # Or wherever you downloaded/cloned Talkr
   ```

3. **Run the install script:**
   ```bash
   chmod +x install_macos.sh
   ./install_macos.sh
   ```

4. **Follow the on-screen instructions** - the script will:
   - Install system dependencies (PortAudio)
   - Create a Python virtual environment
   - Install all required Python packages
   - Launch Talkr for first-time setup

5. **Enter your API key** when the settings dialog appears

6. **You're done!** Look for the 🎙️ icon in your menu bar

---

### Option 2: Manual Installation

If you prefer to install manually or the script doesn't work:

#### Step 1: Install System Dependencies

```bash
# Install Homebrew (if you don't have it)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install PortAudio (required for microphone access)
brew install portaudio
```

#### Step 2: Set Up Python Environment

```bash
# Navigate to Talkr directory
cd /path/to/talkr

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt
```

#### Step 3: Get Your Groq API Key

1. Visit [https://console.groq.com](https://console.groq.com)
2. Sign up for a free account (or log in)
3. Click "Create API Key"
4. Copy the key (it looks like: `gsk_...`)
5. Keep this key handy for the next step

#### Step 4: Launch Talkr

```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Run Talkr
python3 talkr_app.py
```

#### Step 5: First-Time Setup

1. A settings dialog will appear automatically
2. Paste your Groq API key in the "API Key" field
3. (Optional) Customize your keyboard shortcut and audio settings
4. Click "Test API Key" to verify it works
5. Click "Save Settings"
6. Talkr will now appear in your menu bar! 🎙️

---

## 🎯 Building a Standalone App (Advanced)

Want to create a double-clickable application that doesn't require Terminal?

```bash
# Activate virtual environment
source venv/bin/activate

# Build the app
python3 setup.py py2app

# The app will be created in:
# dist/Talkr.app

# Move it to Applications folder
mv dist/Talkr.app /Applications/
```

Now you can launch Talkr from your Applications folder like any other Mac app!

---

## 🔐 Permissions

When you first use Talkr, macOS will ask for permissions:

### Microphone Access
- **Why:** Talkr needs to hear your voice commands
- **When:** First time you start recording
- **Action:** Click "OK" when prompted

### Accessibility/Automation Access
- **Why:** Talkr needs to type text and control apps
- **When:** First time executing a command
- **Action:** Go to System Preferences → Security & Privacy → Privacy → Accessibility
- **Then:** Check the box next to "Terminal" (or "Talkr" if using standalone app)

---

## 🆘 Troubleshooting

### "Command not found: python3"
- Install Python from [python.org](https://www.python.org/downloads/)
- Or use Homebrew: `brew install python`

### "No module named 'pyaudio'" or similar errors
- Make sure virtual environment is activated: `source venv/bin/activate`
- Reinstall dependencies: `pip install -r requirements.txt`

### "PortAudio not found"
- Install with Homebrew: `brew install portaudio`
- If you don't have Homebrew, install from [brew.sh](https://brew.sh)

### Microphone not working
- Go to System Preferences → Security & Privacy → Privacy → Microphone
- Make sure Terminal (or Talkr) is checked
- Try restarting the app

### API key not working
- Make sure you copied the entire key (starts with `gsk_`)
- Check your internet connection
- Verify the key at [console.groq.com](https://console.groq.com)

### App won't start
- Check Terminal output for error messages
- Try reinstalling dependencies: `pip install -r requirements.txt --force-reinstall`
- Make sure you're using Python 3.8 or later

---

## 🔄 Updating Talkr

To update to the latest version:

```bash
cd /path/to/talkr
git pull  # If using git
source venv/bin/activate
pip install -r requirements.txt --upgrade
```

---

## 🗑️ Uninstalling

To remove Talkr:

1. Quit Talkr from the menu bar
2. Delete the Talkr folder
3. (Optional) Remove virtual environment: `rm -rf venv`
4. (Optional) If you built standalone app: `rm -rf /Applications/Talkr.app`

---

## 💬 Need Help?

- Check [USAGE.md](USAGE.md) for how to use Talkr
- Report issues on GitHub
- Join our community discussions

---

## 🎉 Next Steps

Once installed, check out [USAGE.md](USAGE.md) to learn how to:
- Use voice commands
- Customize settings
- Set up keyboard shortcuts
- View your command history

Enjoy your voice-first desktop experience! 🚀
