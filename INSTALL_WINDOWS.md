# 🎙️ Talkr Installation Guide for Windows

**Talkr** is a voice-first desktop copilot that lets you control your Windows PC with your voice. This guide will help you install and set up Talkr in just a few minutes.

---

## 📋 Prerequisites

Before you begin, make sure you have:

1. **Windows 10 or later**
2. **Python 3.8 or later** (check by running `python --version` in Command Prompt)
3. **A Groq API Key** (free - we'll show you how to get one)
4. **A working microphone**

---

## 🚀 Quick Installation (Recommended)

### Option 1: Using the Install Script (Easiest)

1. **Download or clone Talkr** to your computer

2. **Open the Talkr folder** in File Explorer

3. **Double-click `install_windows.bat`**
   - This will automatically install all dependencies
   - Follow the on-screen instructions

4. **Enter your API key** when the settings dialog appears

5. **You're done!** Look for the 🎙️ icon in your system tray (bottom-right corner)

---

### Option 2: Manual Installation

If you prefer to install manually or the script doesn't work:

#### Step 1: Install Python

If you don't have Python installed:

1. Visit [https://www.python.org/downloads/](https://www.python.org/downloads/)
2. Download Python 3.8 or later
3. **IMPORTANT:** During installation, check the box that says **"Add Python to PATH"**
4. Complete the installation

Verify Python is installed:
```cmd
python --version
```

#### Step 2: Set Up Python Environment

Open Command Prompt and navigate to the Talkr directory:

```cmd
cd C:\path\to\talkr
```

Create a virtual environment:
```cmd
python -m venv venv
```

Activate the virtual environment:
```cmd
venv\Scripts\activate
```

Upgrade pip:
```cmd
python -m pip install --upgrade pip
```

#### Step 3: Install Dependencies

Install pipwin (helps with PyAudio installation):
```cmd
pip install pipwin
```

Install PyAudio:
```cmd
pipwin install pyaudio
```

Install all other dependencies:
```cmd
pip install -r requirements.txt
```

#### Step 4: Get Your Groq API Key

1. Visit [https://console.groq.com](https://console.groq.com)
2. Sign up for a free account (or log in)
3. Click "Create API Key"
4. Copy the key (it looks like: `gsk_...`)
5. Keep this key handy for the next step

#### Step 5: Launch Talkr

Make sure your virtual environment is activated:
```cmd
venv\Scripts\activate
```

Run Talkr:
```cmd
python talkr_app_windows.py
```

Or simply double-click `run_talkr_windows.bat`

#### Step 6: First-Time Setup

1. A settings dialog will appear automatically
2. Paste your Groq API key in the "API Key" field
3. (Optional) Customize your keyboard shortcut and audio settings
4. Click "Test API Key" to verify it works
5. Click "Save Settings"
6. Talkr will now appear in your system tray! 🎙️

---

## 🎯 Building a Standalone Executable (Advanced)

Want to create a standalone `.exe` file that doesn't require Python?

### Using PyInstaller

1. **Activate virtual environment:**
   ```cmd
   venv\Scripts\activate
   ```

2. **Build the executable:**
   ```cmd
   pyinstaller talkr_windows.spec
   ```

3. **Find your executable:**
   - The `.exe` will be created in: `dist\Talkr.exe`

4. **Run the standalone app:**
   - Double-click `dist\Talkr.exe`
   - You can move this file anywhere or create a desktop shortcut

---

## 🔐 Permissions

When you first use Talkr, Windows will ask for permissions:

### Microphone Access
- **Why:** Talkr needs to hear your voice commands
- **When:** First time you start recording
- **Action:** Click "Allow" when prompted by Windows

### User Account Control (UAC)
- **Why:** Some automation features may require elevated permissions
- **When:** When executing certain commands
- **Action:** Click "Yes" if you trust the action being performed

---

## 🆘 Troubleshooting

### "Python is not recognized as an internal or external command"
- Python is not in your PATH
- Reinstall Python and check "Add Python to PATH" during installation
- Or add Python manually to your system PATH

### "pip is not recognized"
- Pip should come with Python
- Try: `python -m pip --version`
- If that doesn't work, reinstall Python

### PyAudio installation fails
- Try using pipwin: `pip install pipwin` then `pipwin install pyaudio`
- Or download precompiled wheel from: [https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio)

### Microphone not working
- Go to Windows Settings → Privacy → Microphone
- Make sure "Allow apps to access your microphone" is ON
- Ensure Python is allowed to access the microphone
- Try restarting the app

### API key not working
- Make sure you copied the entire key (starts with `gsk_`)
- Check your internet connection
- Verify the key at [console.groq.com](https://console.groq.com)

### App won't start
- Check the console output for error messages
- Make sure virtual environment is activated
- Try reinstalling dependencies: `pip install -r requirements.txt --force-reinstall`
- Make sure you're using Python 3.8 or later

### System tray icon not appearing
- Check Windows taskbar settings
- Make sure "Show hidden icons" is enabled
- The icon might be in the overflow area (click the ^ arrow in system tray)

---

## 🔄 Updating Talkr

To update to the latest version:

```cmd
cd C:\path\to\talkr
git pull
venv\Scripts\activate
pip install -r requirements.txt --upgrade
```

---

## 🗑️ Uninstalling

To remove Talkr:

1. Quit Talkr from the system tray (right-click icon → "Quit Talkr")
2. Delete the Talkr folder
3. (Optional) Remove virtual environment: Delete the `venv` folder
4. (Optional) Remove Python if you don't need it for other projects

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

---

## 🚀 Quick Start Commands

After installation, you can run Talkr using:

**Simple method (recommended):**
```cmd
Double-click: run_talkr_windows.bat
```

**Command line method:**
```cmd
cd C:\path\to\talkr
venv\Scripts\activate
python talkr_app_windows.py
```

Enjoy your voice-first Windows experience! 🚀
