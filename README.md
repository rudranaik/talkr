# Talkr

## **Project: Talkr – Voice-First Desktop Copilot**

### **Goal**

A cross-platform (macOS + Windows) desktop application that continuously listens to the user, transcribes speech via **Groq STT**, interprets intent using **Groq LLM**, and either:

1. Inserts the spoken text (dictation), or
2. Executes local actions (open apps, type, search, run code, etc.).

---

## **1. Core Architecture**

| Layer          | Technology                                      | Purpose                                          |
| -------------- | ----------------------------------------------- | ------------------------------------------------ |
| UI             | **Tauri** (preferred for speed) or **Electron** | Cross-platform tray app with push-to-talk mic UI |
| Audio Capture  | **WebAudio / PortAudio / PyAudio bridge**       | Record user voice in real time                   |
| STT Engine     | **Groq Whisper-large-v3-turbo API**             | Fast real-time transcription                     |
| Intent Engine  | **Groq GPT-OSS-20B API**                        | Classify and reason on transcription             |
| Action Runtime | **Rust/Python bridge + OS-specific scripts**    | Execute mapped local actions                     |
| Storage        | **SQLite / local JSON**                         | Persist user preferences and shortcuts           |
| Config         | `.env` or GUI                                   | Store Groq keys, hotkeys, etc.                   |

---

## **2. Functional Requirements**

### **2.1. Voice Capture**

* Hotkey (e.g. `Cmd+Space`) to start/stop recording.
* Optional auto-start with voice detection (silence timeout > 1 s).
* Save audio in temporary buffer (PCM 16-bit).
* Stream to Groq STT endpoint every 5 s for partial transcripts.

### **2.2. Speech-to-Text (STT)**

* Use Groq REST endpoint: `https://api.groq.com/openai/v1/audio/transcriptions`
* Model: `whisper-large-v3-turbo`
* Request:

  ```json
  {
    "file": "<audio_chunk>",
    "model": "whisper-large-v3-turbo",
    "response_format": "json"
  }
  ```
* Response fields: `text`, `segments`, `language`.

### **2.3. Intent Parsing**

* Send transcript to Groq LLM endpoint:

  ```
  POST https://api.groq.com/openai/v1/chat/completions
  model: "gpt-oss-20b"
  ```
* System prompt:

  ```
  You are a desktop voice assistant. 
  Decide if the input is dictation or a command. 
  Return strict JSON:
  { "type": "text"|"command", "intent": "<short label>", "args": {...} }
  ```
* Examples:

  * “Open Chrome” → `{"type":"command","intent":"open_app","args":{"app":"Google Chrome"}}`
  * “Write ‘Meeting moved to 3 pm’” → `{"type":"text","intent":"dictate","args":{"text":"Meeting moved to 3 pm"}}`

### **2.4. Action Execution**

#### **Text Mode**

* Paste output into current cursor position using:

  * macOS: `osascript` or `Swift Automation`
  * Windows: `pyautogui` or `keyboard` module

#### **Command Mode**

Supported actions (Phase 1):

| Intent         | Description         | Implementation                            |
| -------------- | ------------------- | ----------------------------------------- |
| open_app       | Launch app by name  | `open -a` (macOS) / `start` (Windows)     |
| search_web     | Open browser search | `https://www.google.com/search?q=<query>` |
| type_text      | Simulate typing     | `pyautogui.write()`                       |
| system_command | Run local shell     | Restricted sandbox                        |

Extensible via YAML plugin registry:
`plugins/system.yaml` → define new intents and handler scripts.

### **2.5. UI**

* Minimal floating window:

  * Mic button (glow while active)
  * Live transcript text
  * “Executing…” or “Typed” status
* System tray icon:

  * Preferences (Groq keys, hotkey, autostart)
  * History viewer (past transcripts + actions)

### **2.6. Storage**

* `flowdesk.db` (SQLite)

  * `transcripts(id, text, intent, created_at)`
  * `settings(key, value)`
  * `plugins(name, path, enabled)`

---

## **3. Non-Functional Requirements**

* Local latency < 2 s end-to-end.
* Offline fallback (optional later via local Whisper + Ollama).
* Configurable keybinding + push-to-talk.
* Secure storage of Groq API key (Keychain / Windows Credential Store).
* Auto-update via GitHub Releases.

---

## **4. API Schema**

**Groq STT call (Python example):**

```python
import requests
resp = requests.post(
  "https://api.groq.com/openai/v1/audio/transcriptions",
  headers={"Authorization": f"Bearer {GROQ_API_KEY}"},
  files={"file": open("audio.wav","rb")},
  data={"model":"whisper-large-v3-turbo"}
)
text = resp.json()["text"]
```

**Groq LLM call:**

```python
payload = {
  "model": "gpt-oss-20b",
  "messages": [
    {"role":"system","content":SYSTEM_PROMPT},
    {"role":"user","content":transcribed_text}
  ],
  "temperature":0.2
}
resp = requests.post(
  "https://api.groq.com/openai/v1/chat/completions",
  headers={"Authorization": f"Bearer {GROQ_API_KEY}"},
  json=payload
)
intent_json = json.loads(resp.json()["choices"][0]["message"]["content"])
```

---

## **5. Data Flow**

```
User speaks
 → Audio captured (microphone)
 → Audio chunk streamed to Groq STT
 → Transcript text received
 → Text sent to Groq LLM for intent parsing
 → Parsed intent → Action executor
 → Result displayed in floating UI
```

---

## **6. Project Structure**

```
flowdesk/
├── src/
│   ├── main.ts (Tauri/Electron entry)
│   ├── ui/ (React/Vue frontend)
│   ├── backend/
│   │   ├── audio_capture.py
│   │   ├── stt_client.py
│   │   ├── llm_client.py
│   │   ├── action_router.py
│   │   ├── db.py
│   └── utils/
│       └── keychain.py
├── assets/
├── package.json / tauri.conf.json
├── requirements.txt
└── README.md
```

---

## **7. Milestones**

| Phase | Deliverable                                    |
| ----- | ---------------------------------------------- |
| 1     | Mic → Groq STT → live transcript (console app) |
| 2     | Add Groq LLM intent parsing                    |
| 3     | Local command executor (open app, type text)   |
| 4     | Electron/Tauri UI with tray icon               |
| 5     | Preferences, history, auto-update              |
| 6     | Plugin SDK + user-defined automations          |

---

## **8. Example User Flows**

**Dictation:**

1. User presses hotkey → speaks "Send an email to Priya about tomorrow's meeting."
2. App transcribes → LLM classifies as text → pastes text in focused window.

---

## **9. Installation Guide**

### **Prerequisites**

- **Python 3.8 or higher**
- **Groq API Key** - Get one from [https://console.groq.com](https://console.groq.com)
- **Operating System**: macOS, Windows, or Linux
- **Microphone** with system permissions

### **Step 1: Install System Dependencies**

#### macOS
```bash
# Install PortAudio (required for PyAudio)
brew install portaudio
```

#### Ubuntu/Debian Linux
```bash
# Install PortAudio and Python development files
sudo apt-get update
sudo apt-get install portaudio19-dev python3-dev python3-pyaudio
```

#### Windows
```bash
# No additional system dependencies needed
# PyAudio wheels are available for Windows via pip
```

### **Step 2: Clone the Repository**

```bash
git clone https://github.com/yourusername/talkr.git
cd talkr
```

### **Step 3: Create Virtual Environment (Recommended)**

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### **Step 4: Install Python Dependencies**

```bash
pip install -r requirements.txt
```

**Dependencies installed:**
- `requests` - HTTP client for Groq API
- `pyaudio` - Audio capture
- `python-dotenv` - Environment configuration
- `pyautogui` - Text typing automation
- `pynput` - Keyboard/mouse control

### **Step 5: Configure Your Groq API Key**

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your Groq API key
nano .env  # or use any text editor
```

**Add your API key to `.env`:**
```env
GROQ_API_KEY=gsk_your_actual_groq_api_key_here
```

**Get your Groq API Key:**
1. Visit [https://console.groq.com](https://console.groq.com)
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key
5. Copy and paste it into your `.env` file

### **Step 6: Set Up Microphone Permissions**

#### macOS
- Go to **System Preferences** → **Security & Privacy** → **Privacy** → **Microphone**
- Grant permission to **Terminal** or your Python executable

#### Linux
```bash
# Ensure your user is in the audio group
sudo usermod -a -G audio $USER
# Log out and back in for changes to take effect
```

#### Windows
- Go to **Settings** → **Privacy** → **Microphone**
- Enable "Allow apps to access your microphone"

### **Step 7: Run Talkr**

```bash
python main.py
```

**You should see:**
```
🚀 Initializing Talkr...
📊 Setting up database...
🎤 Setting up audio capture...
🗣️  Setting up speech-to-text...
🧠 Setting up intent parser...
⚡ Setting up action router...
✅ Talkr initialized successfully!
```

### **Troubleshooting Installation**

#### PyAudio Installation Fails

**macOS:**
```bash
# If pip install fails:
brew install portaudio
pip install --global-option='build_ext' --global-option='-I/usr/local/include' --global-option='-L/usr/local/lib' pyaudio
```

**Linux:**
```bash
# Ensure build tools are installed
sudo apt-get install build-essential python3-dev portaudio19-dev
pip install pyaudio
```

**Windows:**
```bash
# Download pre-built wheel from:
# https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
# Then install:
pip install PyAudio‑0.2.14‑cp310‑cp310‑win_amd64.whl
```

#### Microphone Not Detected

- Check microphone is connected and working in other apps
- Verify system permissions are granted
- Try a different microphone or audio input device
- Check `pavucontrol` (Linux) or Audio MIDI Setup (macOS)

#### Groq API Errors

- Verify API key is correct (no extra spaces)
- Check you have available quota at [https://console.groq.com](https://console.groq.com)
- Ensure stable internet connection
- Check if Groq API is operational

---

## **10. Usage Guide**

### **Starting Talkr**

```bash
# Activate virtual environment (if using one)
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Run the application
python main.py
```

### **Interactive Console Interface**

When Talkr starts, you'll see:

```
============================================================
🎙️  TALKR - Voice-First Desktop Copilot
============================================================

Commands:
  - Press ENTER to start recording
  - Press ENTER again to stop recording
  - Type 'history' to view recent transcripts
  - Type 'quit' or Ctrl+C to exit

============================================================
```

### **Recording and Using Voice Commands**

1. **Press ENTER** to start recording
2. You'll see: `🎤 Recording started... (Press Ctrl+C or your hotkey to stop)`
3. **Speak your command or text**
4. **Press ENTER** again to stop recording
5. Watch as Talkr:
   - 🔄 Transcribes your speech
   - 🧠 Parses your intent
   - ⚡ Executes the action

### **Voice Command Examples**

#### 1. **Dictation (Type Text)**

Simply speak what you want to type - Talkr will automatically detect it's text and type it into your active window:

```
"Meeting moved to 3 pm today"
"Dear John, I wanted to follow up on our conversation"
"The quick brown fox jumps over the lazy dog"
```

**What happens:**
```
📝 Transcript: "Meeting moved to 3 pm today"
🎯 Intent: {"type":"text","intent":"dictate",...}
✍️  Typing: Meeting moved to 3 pm today
✅ Action executed successfully
```

#### 2. **Open Applications**

Launch applications by name:

```
"Open Chrome"
"Open Google Chrome"
"Launch Firefox"
"Open Safari"
"Open Visual Studio Code"
```

**What happens:**
```
📝 Transcript: "Open Chrome"
🎯 Intent: {"type":"command","intent":"open_app","args":{"app":"Google Chrome"}}
🚀 Opening app: Google Chrome
✅ Action executed successfully
```

#### 3. **Web Search**

Search the web instantly:

```
"Search for Python tutorials"
"Search machine learning basics"
"Look up weather forecast"
"Find restaurants near me"
```

**What happens:**
```
📝 Transcript: "Search for Python tutorials"
🎯 Intent: {"type":"command","intent":"search_web","args":{"query":"Python tutorials"}}
🔍 Searching web: Python tutorials
✅ Action executed successfully
```

### **Console Commands**

While in interactive mode, type these commands:

| Command   | Description                           |
|-----------|---------------------------------------|
| `history` | View your last 10 voice transcripts   |
| `help`    | Show help information                 |
| `quit`    | Exit Talkr                            |
| `exit`    | Exit Talkr                            |

### **Viewing History**

Type `history` to see your recent voice interactions:

```
📜 Recent History
============================================================

[2025-01-15 10:30:45]
  Text: Open Chrome
  Intent: open_app (command)

[2025-01-15 10:29:12]
  Text: Meeting moved to 3 pm
  Intent: dictate (text)

[2025-01-15 10:28:03]
  Text: Search for Python tutorials
  Intent: search_web (command)
```

### **How Talkr Understands You**

Talkr uses AI to intelligently determine whether you want to:

1. **Type text** (dictation mode)
2. **Execute a command** (command mode)

You don't need special keywords - just speak naturally!

**Examples:**

| You Say                           | Talkr Does                                    |
|-----------------------------------|-----------------------------------------------|
| "Open Chrome"                     | Opens Chrome browser                          |
| "Chrome is my favorite browser"   | Types the text (dictation)                    |
| "Search for Python"               | Opens Google search for Python                |
| "Python is a great language"      | Types the text (dictation)                    |
| "Launch Slack"                    | Opens Slack application                       |
| "slack off for a bit"             | Types the text (dictation)                    |

The LLM understands context and intent!

### **Tips for Best Results**

#### Audio Quality
- **Use a good microphone** - Built-in laptop mics work, but external mics are better
- **Quiet environment** - Minimize background noise
- **Speak clearly** - Normal pace, don't rush
- **Distance** - Stay 6-12 inches from microphone

#### Recording Duration
- Keep recordings **under 30 seconds** for best results
- For longer dictation, record in chunks
- Brief pause before and after speaking helps

#### Application Names
- Use full application names: "Google Chrome" not just "Chrome"
- Try variations if one doesn't work: "Chrome", "Google Chrome", "Chrome Browser"

#### Text Dictation
- **Click into a text field** before dictating
- The text will be typed where your cursor is
- Works in any application: browsers, editors, forms, etc.

### **Keyboard Shortcuts**

| Shortcut  | Action                            |
|-----------|-----------------------------------|
| `Enter`   | Start/Stop recording              |
| `Ctrl+C`  | Stop recording & exit gracefully  |

### **Database Storage**

All your transcripts are saved locally in `talkr.db` (SQLite database):

- **Location**: `./talkr.db` in the project directory
- **Contents**: All transcripts, intents, and timestamps
- **Privacy**: Never leaves your computer (except API calls to Groq)
- **Backup**: Copy `talkr.db` to backup your history

### **Security & Privacy**

#### What Gets Sent to Groq
- Audio files (for transcription)
- Transcribed text (for intent parsing)

#### What Stays Local
- Your API key (stored in `.env`)
- All transcripts (stored in `talkr.db`)
- Application logic and execution

#### Best Practices
- ⚠️ **Never commit `.env` file** to git (already in `.gitignore`)
- ✅ Keep your Groq API key secure
- ✅ Audio files are temporary and deleted after processing
- ✅ All data stays on your machine except API calls

---

## **11. Advanced Usage**

### **Customizing Configuration**

Edit `.env` to customize behavior:

```env
# Groq API Configuration
GROQ_API_KEY=your_groq_api_key_here

# Audio Settings
SAMPLE_RATE=16000          # Audio sample rate (Hz)
CHUNK_DURATION=5           # Audio chunk size (seconds)
SILENCE_TIMEOUT=1.5        # Silence detection timeout

# Hotkey (future feature)
HOTKEY=cmd+space

# Database
DB_PATH=talkr.db
```

### **Custom System Prompt**

Edit `src/utils/config.py` to change how the LLM interprets commands:

```python
self.system_prompt = """You are a desktop voice assistant.
Decide if the input is dictation or a command.
Return strict JSON:
{ "type": "text"|"command", "intent": "<short label>", "args": {...} }

[Add your custom instructions here]
"""
```

### **Adding New Command Types**

Edit `src/backend/action_router.py` to add new intents:

```python
def _handle_command(self, intent: str, args: Dict[str, Any]) -> bool:
    if intent == 'open_app':
        return self._open_app(args.get('app', ''))
    elif intent == 'my_custom_intent':
        return self._my_custom_handler(args)
    # Add more intents here
```

### **Database Queries**

Access your transcript history programmatically:

```python
from src.backend.db import Database

db = Database('talkr.db')

# Get recent transcripts
transcripts = db.get_transcripts(limit=100)
for t in transcripts:
    print(f"{t['created_at']}: {t['text']}")

# Get specific setting
api_key = db.get_setting('groq_api_key')
```

---

## **12. Troubleshooting**

### **No Audio Detected**

**Problem**: Recording starts but no audio is captured

**Solutions:**
- Check microphone permissions (see Installation guide)
- Verify microphone is working in other applications
- Try speaking louder or closer to microphone
- Check input device: `python -m sounddevice` to list devices

### **Transcription Errors**

**Problem**: Speech is not transcribed correctly

**Solutions:**
- Speak more clearly and slowly
- Reduce background noise
- Check internet connection (Groq API requires internet)
- Try recording in shorter segments
- Verify Groq API is operational

### **Commands Not Executing**

**Problem**: Commands recognized but don't execute

**Solutions:**
- **For app launching**: Use full application name
  - ✅ "Google Chrome"
  - ❌ "Chrome"
- **For dictation**: Click into a text field first
- Check console output for specific error messages
- Verify application is installed and accessible

### **API Errors**

**Problem**: Groq API calls failing

**Solutions:**
- Verify API key is correct in `.env` (no extra spaces)
- Check API quota at [https://console.groq.com](https://console.groq.com)
- Ensure stable internet connection
- Check Groq API status page
- Try reducing recording length (API has size limits)

### **Import Errors**

**Problem**: `ModuleNotFoundError` or import errors

**Solutions:**
```bash
# Reinstall dependencies
pip install -r requirements.txt

# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Check Python version (3.8+ required)
python --version
```

---

## **13. Current Implementation Status**

### ✅ **Completed (Phases 1-3)**

- [x] Audio capture with PyAudio
- [x] Groq Whisper STT integration
- [x] Groq LLM intent parsing
- [x] Text dictation (types into active window)
- [x] Application launching
- [x] Web search functionality
- [x] SQLite database for transcripts
- [x] Configuration management
- [x] Interactive console interface
- [x] Cross-platform support (macOS, Windows, Linux)

### 🚧 **Future Enhancements (Phases 4-6)**

- [ ] **Phase 4**: Tauri/Electron GUI with system tray
- [ ] **Phase 5**: Global hotkey support (activate from anywhere)
- [ ] **Phase 6**: Plugin SDK for custom automations
- [ ] Auto-update via GitHub Releases
- [ ] Offline mode (local Whisper + Ollama)
- [ ] Voice feedback (text-to-speech responses)
- [ ] Floating overlay UI
- [ ] Multiple language support

---

## **14. Additional Resources**

### **Documentation**
- [QUICKSTART.md](QUICKSTART.md) - Get started in 5 minutes
- [INSTALL.md](INSTALL.md) - Detailed installation guide
- [USAGE.md](USAGE.md) - Comprehensive usage documentation

### **External Links**
- [Groq Console](https://console.groq.com) - Get API keys
- [Groq Documentation](https://console.groq.com/docs) - API reference
- [PyAudio Documentation](https://people.csail.mit.edu/hubert/pyaudio/docs/) - Audio library docs

### **Getting Help**
- 🐛 **Bug Reports**: Open an issue on GitHub
- 💡 **Feature Requests**: Open an issue with enhancement tag
- 📖 **Questions**: Check existing issues or create a new one

---

## **15. Contributing**

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## **16. License**

This project is open source. See [LICENSE](LICENSE) file for details.

---

## **17. Acknowledgments**

- **Groq** for providing fast STT and LLM APIs
- **PyAudio** for cross-platform audio capture
- **PyAutoGUI** for keyboard/mouse automation
- All contributors and users of Talkr

---

**Made with ❤️ for voice-first productivity**