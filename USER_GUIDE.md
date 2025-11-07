# 🎙️ Talkr User Guide

Welcome to Talkr! This guide will help you get the most out of your voice-first desktop copilot.

---

## 📍 Quick Start

After installation, you'll see the 🎙️ icon in your menu bar (top-right corner of your screen).

### First Time Setup

1. Click the 🎙️ icon
2. Select "Settings"
3. Enter your Groq API key (get one free at [console.groq.com](https://console.groq.com))
4. Click "Test API Key" to verify
5. Click "Save Settings"
6. You're ready to go!

---

## 🎯 How to Use Talkr

### Method 1: Continuous Listening (Hands-Free)

Best for extended voice input sessions.

1. Click 🎙️ icon in menu bar
2. Select **"Start Listening"**
3. The icon will turn red: 🎙️🔴
4. Speak naturally - Talkr is always listening
5. Click **"Stop Listening"** when done

**Use cases:**
- Dictating long documents
- Writing emails hands-free
- Coding by voice
- Multitasking while controlling your computer

### Method 2: Manual Recording (Push-to-Talk)

Best for individual commands.

1. Click 🎙️ icon in menu bar
2. Select **"Start Recording"**
3. Speak your command
4. Select **"Stop Recording"**
5. Talkr processes and executes

**Use cases:**
- Quick commands
- Opening applications
- Web searches
- Short text input

---

## 🗣️ What You Can Say

### Text Dictation

Just speak naturally, and Talkr will type it into your active window.

**Examples:**
- "Meeting moved to 3 PM today"
- "Dear Sarah, I hope this email finds you well"
- "function calculate total returns sum of all items"

**Tips:**
- Speak punctuation: "comma", "period", "question mark"
- Say "new line" for line breaks
- Say "new paragraph" for paragraph breaks

### Application Commands

Tell Talkr to open applications.

**Format:** "Open [application name]"

**Examples:**
- "Open Chrome"
- "Open Safari"
- "Open Microsoft Word"
- "Open Terminal"
- "Launch Finder"

### Web Search

Ask Talkr to search the web.

**Format:** "Search for [query]" or "Google [query]"

**Examples:**
- "Search for Python tutorials"
- "Google weather in San Francisco"
- "Look up best restaurants near me"

---

## ⚙️ Settings

Access settings by clicking 🎙️ → **Settings**

### API Configuration

**Groq API Key**
- Required for Talkr to work
- Get free at [console.groq.com](https://console.groq.com)
- Click "Test API Key" to verify

### Keyboard Shortcut

Choose your activation key:
- `Cmd + Space` (default)
- `Cmd + Shift + Space`
- `Ctrl + Space`
- `Ctrl + Shift + Space`
- `Option + Space`

*Note: Global hotkeys coming in future update*

### Audio Settings

**Sample Rate**
- 16000 Hz (default, recommended)
- 22050 Hz
- 44100 Hz (CD quality, higher API usage)
- 48000 Hz (high quality, higher API usage)

**Recording Chunk**
- How long to record before processing
- 5 seconds (default)
- Shorter = more responsive, more API calls
- Longer = fewer interruptions, better for long phrases

**Silence Timeout**
- How long to wait for silence before stopping
- 1.5 seconds (default)
- Shorter = faster response, may cut off speech
- Longer = won't miss words, slower response

### Auto-Start

Check "Launch Talkr automatically when I log in" to have Talkr start with macOS.

---

## 📊 View History

Click 🎙️ → **View History** to see your recent transcripts.

**What's saved:**
- All voice transcripts
- Command type (text/command)
- Timestamp
- Action taken

**Privacy:**
- All history stored locally on your Mac
- Never shared with anyone
- Database location: `talkr.db` in Talkr folder

---

## 🔐 Privacy & Security

### What Gets Sent to Groq

- Audio recordings (for transcription)
- Transcribed text (for understanding intent)

### What Stays on Your Mac

- Your API key
- All transcripts and history
- Your settings
- Temporary audio files (deleted after processing)

### Permissions

**Microphone Access**
- Required to hear your voice
- Grant in System Preferences → Privacy → Microphone

**Accessibility Access**
- Required to type text and control apps
- Grant in System Preferences → Privacy → Accessibility

---

## 💡 Tips & Best Practices

### For Best Transcription

1. **Speak clearly** - No need to shout, just be clear
2. **Minimize background noise** - Close windows, mute music
3. **Use a good microphone** - Built-in Mac mic works, external is better
4. **Speak at normal pace** - Not too fast, not too slow
5. **Pause briefly** between sentences

### For Commands

1. **Be specific** - "Open Chrome" not "Open browser"
2. **Use full app names** - "Microsoft Word" not "Word"
3. **Keep it natural** - No need for robot speak
4. **Wait for confirmation** - Let Talkr finish processing

### For Dictation

1. **Say punctuation** - "comma", "period", "exclamation point"
2. **Spell unusual words** - "C-A-M-E-L-C-A-S-E"
3. **Edit after** - It's okay to fix typos manually
4. **Use natural language** - Full sentences work best

---

## 🐛 Troubleshooting

### Talkr isn't responding to my voice

1. Check the menu bar icon - is it red? 🎙️🔴
2. Make sure you granted microphone permissions
3. Check your microphone is working (try another app)
4. Verify internet connection (required for Groq API)

### Transcription is inaccurate

1. Reduce background noise
2. Speak more clearly
3. Use a better microphone
4. Check that you're speaking in English (Groq Whisper supports many languages)

### Commands aren't executing

1. Be more specific with app names
2. Check Accessibility permissions are granted
3. Try manual recording instead of continuous listening
4. Check history to see if Talkr understood correctly

### "API Key Invalid" error

1. Verify key at [console.groq.com](https://console.groq.com)
2. Make sure you copied the entire key
3. Check for extra spaces
4. Try generating a new key

### App crashes or freezes

1. Restart Talkr
2. Check for updates
3. Reinstall dependencies: `pip install -r requirements.txt --force-reinstall`
4. Check Terminal output for error messages

---

## 🎓 Advanced Usage

### Custom Settings

Edit `.env` file in Talkr folder for advanced configuration:

```bash
# Custom database location
DB_PATH=/path/to/custom/talkr.db

# Model selection (advanced users)
STT_MODEL=whisper-large-v3-turbo
LLM_MODEL=llama-3.3-70b-versatile
```

### Database Access

Your history is stored in SQLite database (`talkr.db`).

Access with any SQLite viewer or:
```bash
sqlite3 talkr.db
SELECT * FROM transcripts ORDER BY created_at DESC LIMIT 10;
```

### Running in Background

Talkr runs as a menu bar app by default (no dock icon).

To run minimized:
1. Launch Talkr
2. It appears only in menu bar
3. Access via 🎙️ icon
4. Quit from menu: 🎙️ → Quit Talkr

---

## 🔄 Updates

To update Talkr:

```bash
cd /path/to/talkr
git pull  # If using git
source venv/bin/activate
pip install -r requirements.txt --upgrade
```

---

## 📞 Support

### Getting Help

1. Check this guide first
2. Review [INSTALL_MACOS.md](INSTALL_MACOS.md)
3. Search existing GitHub issues
4. Create new issue with:
   - macOS version
   - Python version
   - Error messages
   - Steps to reproduce

### Feature Requests

We'd love to hear your ideas! Submit feature requests on GitHub.

---

## 🚀 What's Next

### Upcoming Features

- Global hotkey support
- Custom voice commands
- Plugin system
- Multiple language support
- Offline mode (local Whisper + Ollama)
- Voice feedback (text-to-speech)
- Team sharing and collaboration

---

## 🎉 You're All Set!

You now know everything you need to use Talkr effectively. Start speaking, and let Talkr handle the rest!

**Remember:** Talkr gets better with use. The more you use it, the better you'll understand its capabilities.

Enjoy your voice-first desktop experience! 🚀
