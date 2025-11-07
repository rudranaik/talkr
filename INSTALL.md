# Talkr Installation Guide

## Prerequisites

- **Python 3.8 or higher**
- **Groq API Key** (Get one from [https://console.groq.com](https://console.groq.com))
- **Operating System**: macOS, Windows, or Linux

## Step 1: Install System Dependencies

### macOS
```bash
# Install PortAudio (required for PyAudio)
brew install portaudio
```

### Ubuntu/Debian Linux
```bash
# Install PortAudio and Python development files
sudo apt-get update
sudo apt-get install portaudio19-dev python3-dev python3-pyaudio
```

### Windows
```bash
# No additional system dependencies needed
# PyAudio wheels are available for Windows
```

## Step 2: Clone the Repository

```bash
git clone <your-repo-url>
cd talkr
```

## Step 3: Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

## Step 4: Install Python Dependencies

```bash
pip install -r requirements.txt
```

## Step 5: Configure Environment

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your Groq API key
# You can use any text editor:
nano .env
# or
vim .env
```

Add your Groq API key to the `.env` file:

```env
GROQ_API_KEY=your_actual_groq_api_key_here
```

## Step 6: Verify Installation

```bash
# Make main.py executable (macOS/Linux)
chmod +x main.py

# Run Talkr
python main.py
```

You should see:
```
🚀 Initializing Talkr...
📊 Setting up database...
🎤 Setting up audio capture...
🗣️  Setting up speech-to-text...
🧠 Setting up intent parser...
⚡ Setting up action router...
✅ Talkr initialized successfully!
```

## Troubleshooting

### PyAudio Installation Issues

**macOS:**
```bash
# If pip install fails, try:
pip install --global-option='build_ext' --global-option='-I/usr/local/include' --global-option='-L/usr/local/lib' pyaudio
```

**Linux:**
```bash
# Make sure development packages are installed:
sudo apt-get install build-essential python3-dev
```

**Windows:**
```bash
# Download pre-built wheel from:
# https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
# Then install with:
pip install PyAudio‑0.2.14‑cp310‑cp310‑win_amd64.whl
```

### Microphone Permissions

**macOS:**
- Go to System Preferences → Security & Privacy → Privacy → Microphone
- Grant permission to Terminal or your Python executable

**Linux:**
- Ensure your user is in the `audio` group:
  ```bash
  sudo usermod -a -G audio $USER
  ```

### Groq API Issues

- Verify your API key is correct
- Check your API quota at [https://console.groq.com](https://console.groq.com)
- Ensure you have credits/quota available

## Next Steps

See [USAGE.md](USAGE.md) for how to use Talkr!
