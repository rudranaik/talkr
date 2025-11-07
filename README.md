# 🎙️ Talkr - Voice-First Desktop Copilot

> Control your Mac or Windows PC with your voice. Dictate text, open apps, search the web—all hands-free.

![macOS](https://img.shields.io/badge/macOS-10.13+-blue.svg)
![Windows](https://img.shields.io/badge/Windows-10+-blue.svg)
![Python](https://img.shields.io/badge/Python-3.8+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## ✨ What is Talkr?

**Talkr** is a voice-first desktop copilot that lets you control your computer using natural speech. It continuously listens to your voice, transcribes what you say using AI, understands your intent, and either types the text or executes commands—all hands-free.

### 🎯 Key Features

- 🎤 **Hands-Free Voice Input** - Continuous listening mode or push-to-talk
- ⚡ **Fast & Accurate** - Powered by Groq's Whisper and Llama models
- 📝 **Smart Dictation** - Natural speech to text in any application
- 🚀 **Command Execution** - Open apps, search web, control your computer
- 🔐 **Privacy-First** - All data stored locally, you control your API key
- 🎨 **Native Apps** - Menu bar app (macOS) or System tray app (Windows)
- ⚙️ **Easy Setup** - User-friendly GUI, no coding required
- 🖥️ **Cross-Platform** - Works on macOS and Windows

---

## 🎬 Quick Demo

```
You Say                          →  Talkr Does
──────────────────────────────────────────────────────
"Open Chrome"                    →  Opens Google Chrome
"Search for Python tutorials"    →  Opens web search
"Meeting moved to 3 PM today"    →  Types text in active window
```

---

## 📦 Installation

### macOS Users

1. **Download Talkr**
   ```bash
   # Download or clone the repository
   git clone https://github.com/yourusername/talkr.git
   cd talkr
   ```

2. **Run the Install Script**
   ```bash
   chmod +x install_macos.sh
   ./install_macos.sh
   ```

3. **Get Your Free API Key**
   - Visit [console.groq.com](https://console.groq.com)
   - Sign up (it's free!)
   - Create an API key

4. **Launch Talkr**
   ```bash
   ./run_talkr.sh
   ```

5. **Enter Your API Key** and start using!

See [INSTALL_MACOS.md](INSTALL_MACOS.md) for detailed installation instructions.

### Windows Users

1. **Download Talkr** to your computer

2. **Run the Install Script**
   - Double-click `install_windows.bat`
   - Follow on-screen instructions

3. **Get Your Free API Key**
   - Visit [console.groq.com](https://console.groq.com)
   - Sign up (it's free!)
   - Create an API key

4. **Launch Talkr**
   - Double-click `run_talkr_windows.bat`
   - Or run: `python talkr_app_windows.py`

5. **Enter Your API Key** and start using!

See [INSTALL_WINDOWS.md](INSTALL_WINDOWS.md) for detailed installation instructions.

---

## 🚀 Usage

### Launching Talkr

**macOS:**
```bash
./run_talkr.sh
# Or: python3 talkr_app.py
```

**Windows:**
```cmd
Double-click: run_talkr_windows.bat
# Or: python talkr_app_windows.py
```

### Using Talkr

1. **Find the 🎙️ icon**
   - macOS: Menu bar (top-right corner)
   - Windows: System tray (bottom-right corner)

2. **Choose a mode:**
   - **Start Listening** - Continuous hands-free mode
   - **Start Recording** - Manual push-to-talk mode

3. **Speak naturally:**
   - For dictation: Just speak what you want to type
   - For commands: "Open [app name]" or "Search for [query]"

4. **Access features:**
   - **Settings** - Configure API key, shortcuts, audio settings
   - **View History** - See your recent transcripts
   - **Quit Talkr** - Stop the application

See [USER_GUIDE.md](USER_GUIDE.md) for comprehensive usage instructions.

---

## 🎤 What You Can Say

### Dictation
Just speak naturally, and Talkr types it:
- "Dear Sarah, I hope this email finds you well."
- "Meeting moved to 3 PM today."
- "TODO: Fix the authentication bug in login module."

### Commands
Tell Talkr what to do:
- "Open Chrome" - Opens Google Chrome
- "Open Terminal" - Opens Terminal app
- "Search for Python tutorials" - Opens web search
- "Launch Finder" - Opens Finder

---

## ⚙️ Configuration

### Settings Dialog

Access via: 🎙️ menu bar icon → Settings

**API Configuration**
- Groq API Key (required)
- Test API key to verify it works

**Keyboard Shortcut**
- Choose your preferred activation key
- Options: Cmd+Space, Cmd+Shift+Space, etc.

**Audio Settings**
- Sample Rate: 16000 Hz (default, recommended)
- Recording Chunk: 5 seconds (default)
- Silence Timeout: 1.5 seconds (default)

**Auto-Start**
- Launch Talkr automatically when you log in

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│              GUI Layer                      │
│  macOS: rumps (Menu Bar)                   │
│  Windows: pystray (System Tray)            │
│  Settings: tkinter (Cross-platform)        │
└────────────────┬────────────────────────────┘
                 │
┌────────────────▼────────────────────────────┐
│         Talkr Core Engine                  │
├─────────────────────────────────────────────┤
│  • Audio Capture (PyAudio)                 │
│  • Speech-to-Text (Groq Whisper API)       │
│  • Intent Parsing (Groq Llama API)         │
│  • Action Execution (PyAutoGUI)            │
│  • Database (SQLite)                       │
└─────────────────────────────────────────────┘
```

### Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| macOS GUI | rumps + tkinter | Menu bar app + settings dialog |
| Windows GUI | pystray + tkinter | System tray app + settings dialog |
| Audio Capture | PyAudio | Record microphone input |
| STT Engine | Groq Whisper API | Speech-to-text transcription |
| Intent Parser | Groq Llama API | Understand user intent |
| Action Execution | PyAutoGUI, subprocess | Type text, open apps |
| Database | SQLite3 | Store transcripts and settings |
| macOS Bundling | py2app | Create standalone .app |
| Windows Bundling | PyInstaller | Create standalone .exe |

---

## 📂 Project Structure

```
talkr/
├── talkr_app.py                  # macOS application launcher
├── talkr_app_windows.py          # Windows application launcher
├── main.py                       # Original console version
├── setup.py                      # py2app configuration (macOS)
├── talkr_windows.spec            # PyInstaller spec (Windows)
├── requirements.txt              # Python dependencies
├── install_macos.sh              # macOS installation script
├── install_windows.bat           # Windows installation script
├── run_talkr.sh                  # macOS launch script
├── run_talkr_windows.bat         # Windows launch script
├── .env.example                  # Configuration template
│
├── src/
│   ├── gui/
│   │   ├── settings_dialog.py        # Settings GUI (cross-platform)
│   │   ├── menu_bar_app.py           # macOS menu bar application
│   │   └── system_tray_app.py        # Windows system tray application
│   │
│   ├── backend/
│   │   ├── audio_capture.py          # Audio recording
│   │   ├── stt_client.py             # Groq Whisper client
│   │   ├── llm_client.py             # Groq LLM client
│   │   ├── action_router.py          # Command execution
│   │   └── db.py                     # Database management
│   │
│   └── utils/
│       └── config.py                 # Configuration loader
│
└── docs/
    ├── README.md                     # This file
    ├── INSTALL_MACOS.md             # macOS installation guide
    ├── INSTALL_WINDOWS.md           # Windows installation guide
    ├── USER_GUIDE.md                # User manual
    ├── QUICKSTART.md                # 5-minute quick start
    ├── INSTALL.md                   # Detailed installation
    └── USAGE.md                     # Usage documentation
```

---

## 🔒 Privacy & Security

### What Talkr Sends to Groq

- Audio recordings (for transcription only)
- Transcribed text (for intent understanding only)

### What Stays Local

- ✅ Your API key (stored in `.env` and local database)
- ✅ All transcripts and history (`talkr.db`)
- ✅ All settings and preferences
- ✅ Temporary audio files (deleted immediately after use)

### Your Control

- You own your Groq API key
- You can delete all data anytime
- You can review all transcripts in the database
- No telemetry or tracking

---

## 🛠️ Building Standalone Apps

Want a double-clickable application?

### macOS (.app)

```bash
# Activate virtual environment
source venv/bin/activate

# Build macOS app bundle
python3 setup.py py2app

# App created in dist/Talkr.app
# Move to Applications folder
mv dist/Talkr.app /Applications/
```

Now you can launch Talkr from Applications like any other Mac app!

### Windows (.exe)

```cmd
# Activate virtual environment
venv\Scripts\activate

# Build Windows executable
pyinstaller talkr_windows.spec

# Executable created in dist\Talkr.exe
# You can move this anywhere or create a desktop shortcut
```

Now you can launch Talkr by double-clicking the .exe file!

---

## 🐛 Troubleshooting

### Common Issues

**"Command not found: python3"**
- Install Python from [python.org](https://www.python.org/downloads/)
- Or use Homebrew: `brew install python`

**"No module named 'pyaudio'"**
- Make sure virtual environment is activated: `source venv/bin/activate`
- Reinstall dependencies: `pip install -r requirements.txt`

**Microphone not working**
- Grant microphone permissions: System Preferences → Privacy → Microphone
- Check Terminal (or Talkr app) is listed and enabled

**API key not working**
- Verify at [console.groq.com](https://console.groq.com)
- Make sure you copied the entire key (starts with `gsk_`)
- Click "Test API Key" in settings to verify

See [USER_GUIDE.md](USER_GUIDE.md) for more troubleshooting tips.

---

## 📚 Documentation

- [USER_GUIDE.md](USER_GUIDE.md) - Comprehensive user manual
- [INSTALL_MACOS.md](INSTALL_MACOS.md) - Detailed installation guide
- [QUICKSTART.md](QUICKSTART.md) - 5-minute quick start
- [INSTALL.md](INSTALL.md) - Advanced installation
- [USAGE.md](USAGE.md) - Usage examples

---

## 🗺️ Roadmap

### Current Status: Cross-Platform Complete ✅

- ✅ Phase 1: Console-based voice input
- ✅ Phase 2: STT + LLM integration
- ✅ Phase 3: Action execution (text typing, app launching)
- ✅ Phase 4: GUI Application (macOS menu bar + Windows system tray)
- ✅ **Phase 5: Windows support - COMPLETE!**

### Coming Soon

- [ ] Phase 6: Global hotkey support
- [ ] Phase 7: Plugin system for custom commands
- [ ] Phase 8: Multi-language support
- [ ] Phase 9: Offline mode (local Whisper + Ollama)
- [ ] Phase 10: Voice feedback (text-to-speech)
- [ ] Phase 11: Linux support

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **Report Bugs** - Open an issue with details
2. **Suggest Features** - Share your ideas
3. **Improve Docs** - Help make guides clearer
4. **Submit PRs** - Fix bugs or add features

---

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details

---

## 🙏 Acknowledgments

- **Groq** - For lightning-fast AI APIs
- **rumps** - For making macOS menu bar apps easy
- **pystray** - For making Windows system tray apps easy
- **PyAudio** - For cross-platform audio capture
- **py2app** - For macOS app bundling
- **PyInstaller** - For Windows executable bundling

---

## 📞 Support

- 📖 Check [USER_GUIDE.md](USER_GUIDE.md) for help
- 🐛 Report issues on GitHub
- 💬 Join our community discussions
- ⭐ Star the repo if you find it useful!

---

## 🎉 Get Started Now

### macOS

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/talkr.git
cd talkr

# 2. Run installer
chmod +x install_macos.sh
./install_macos.sh

# 3. Get API key at https://console.groq.com

# 4. Launch Talkr
./run_talkr.sh

# 5. Start speaking! 🎤
```

### Windows

```cmd
# 1. Download/clone Talkr
# 2. Double-click install_windows.bat
# 3. Get API key at https://console.groq.com
# 4. Double-click run_talkr_windows.bat
# 5. Start speaking! 🎤
```

---

**Made with ❤️ by the Talkr Team**

*Control your computer with your voice. It's that simple.*
