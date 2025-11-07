# Talkr Quick Start Guide

Get up and running with Talkr in 5 minutes!

## 1. Install Dependencies

```bash
# Install system dependencies (macOS)
brew install portaudio

# Or on Linux
sudo apt-get install portaudio19-dev python3-dev

# Install Python packages
pip install -r requirements.txt
```

## 2. Set Up Groq API Key

```bash
# Copy example env file
cp .env.example .env

# Edit and add your Groq API key
# Get one from: https://console.groq.com
nano .env
```

In `.env`:
```
GROQ_API_KEY=gsk_your_actual_key_here
```

## 3. Run Talkr

```bash
python main.py
```

## 4. Try It Out!

1. Press **ENTER** to start recording
2. Say: **"Open Chrome"** or **"Search for Python tutorials"**
3. Press **ENTER** to stop
4. Watch it transcribe and execute!

## Example Commands

- **Dictation**: "Meeting moved to 3 pm"
- **Open App**: "Open Chrome", "Launch Firefox"
- **Web Search**: "Search for machine learning"

## That's It!

For detailed documentation, see:
- [INSTALL.md](INSTALL.md) - Full installation guide
- [USAGE.md](USAGE.md) - Complete usage documentation
- [README.md](README.md) - Architecture and technical details

---

**Happy voice commanding! 🎙️**
