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

1. User presses hotkey → speaks “Send an email to Priya about tomorrow’s meeting.”
2. App transcribes → LLM classifies as text → pastes text in focused window.
