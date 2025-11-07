# Talkr Usage Guide

## Starting Talkr

```bash
python main.py
```

## Interactive Console Mode

When you start Talkr, you'll see the interactive console:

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

## Recording Voice Commands

1. **Press ENTER** to start recording
2. **Speak** your command or dictation
3. **Press ENTER** again to stop recording

The app will then:
1. Transcribe your speech using Groq Whisper
2. Parse your intent using Groq LLM
3. Execute the appropriate action

## Voice Commands Examples

### Dictation (Text Input)

Simply speak what you want to type:

- "Meeting moved to 3 pm"
- "Send an email to John about the project update"
- "The quick brown fox jumps over the lazy dog"

The text will be typed into your currently focused window.

### Application Commands

Open applications by name:

- "Open Chrome"
- "Open Google Chrome"
- "Launch Firefox"
- "Open Safari"

### Web Search Commands

Search the web:

- "Search for Python tutorials"
- "Search Python best practices"
- "Look up weather forecast"

### How It Works

Talkr uses AI to determine if your speech is:
1. **Text to type** (dictation)
2. **A command to execute** (open app, search, etc.)

You don't need to use specific keywords - just speak naturally!

## Console Commands

While in the interactive mode, you can type these commands:

- `history` - View your recent voice transcripts and actions
- `help` - Show help information
- `quit` or `exit` - Exit Talkr

## Viewing History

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
```

## Tips for Best Results

### Audio Quality

- Use a good microphone
- Record in a quiet environment
- Speak clearly and at a normal pace
- Avoid background noise

### Recording Duration

- Keep recordings under 30 seconds for best results
- The app works best with clear, concise commands
- Pause briefly before and after speaking

### Command Phrasing

**Good examples:**
- "Open Chrome"
- "Search for Python tutorials"
- "Type: Hello World"

**What works naturally:**
- Just say what you want - the AI is smart!
- "Launch Slack"
- "Find information about machine learning"

## Keyboard Shortcuts

Currently in console mode, shortcuts are:
- `Ctrl+C` - Stop recording and exit gracefully
- `Enter` - Start/stop recording

## Database

All your transcripts and actions are saved in `talkr.db` (SQLite database).

You can:
- View history with the `history` command
- Query the database directly with any SQLite client
- Back up the file to preserve your history

## Security & Privacy

- Your Groq API key is stored in `.env` file (never commit this!)
- Audio is temporarily recorded and then deleted after processing
- Transcripts are stored locally in `talkr.db`
- No data is sent anywhere except to Groq API for processing

## Troubleshooting

### No Audio Detected

- Check microphone permissions
- Verify microphone is working in other apps
- Try speaking louder or closer to the mic

### Transcription Errors

- Speak more clearly
- Reduce background noise
- Ensure good internet connection (Groq API requires internet)

### Commands Not Executing

- Make sure the app name is correct (e.g., "Google Chrome" not just "Chrome")
- For dictation, click into a text field before recording
- Check console output for specific error messages

### API Errors

- Verify your Groq API key in `.env`
- Check you have available quota
- Ensure internet connection is stable

## Advanced Usage

### Custom System Prompt

You can edit the system prompt in `src/utils/config.py` to change how the AI interprets commands.

### Adding New Command Types

Edit `src/backend/action_router.py` to add new intent handlers.

### Database Queries

Access your history programmatically:

```python
from src.backend.db import Database

db = Database('talkr.db')
transcripts = db.get_transcripts(limit=100)
for t in transcripts:
    print(t)
```

## Future Features (Roadmap)

- **Hotkey activation** - Global keyboard shortcut to start/stop
- **System tray UI** - Minimal floating window
- **Auto-update** - Automatic updates via GitHub releases
- **Offline mode** - Local Whisper + Ollama support
- **Plugin system** - Custom automations and commands
- **Voice feedback** - Text-to-speech responses

## Getting Help

- Check the [README.md](README.md) for architecture details
- Review [INSTALL.md](INSTALL.md) for setup issues
- Open an issue on GitHub for bugs or feature requests

---

**Enjoy using Talkr! 🎙️**
