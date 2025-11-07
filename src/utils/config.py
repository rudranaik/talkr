"""
Configuration management for Talkr
Loads settings from .env file and provides defaults
"""
import os
from dotenv import load_dotenv
from typing import Optional


class Config:
    def __init__(self):
        # Load environment variables
        load_dotenv()

        # Groq API
        self.groq_api_key = os.getenv('GROQ_API_KEY', '')

        # Audio settings
        self.sample_rate = int(os.getenv('SAMPLE_RATE', '16000'))
        self.chunk_duration = int(os.getenv('CHUNK_DURATION', '5'))
        self.silence_timeout = float(os.getenv('SILENCE_TIMEOUT', '1.5'))

        # Hotkey settings
        self.hotkey = os.getenv('HOTKEY', 'cmd+space')

        # Database
        self.db_path = os.getenv('DB_PATH', 'talkr.db')

        # API endpoints
        self.groq_stt_url = "https://api.groq.com/openai/v1/audio/transcriptions"
        self.groq_llm_url = "https://api.groq.com/openai/v1/chat/completions"

        # Models
        self.stt_model = "whisper-large-v3-turbo"
        self.llm_model = "llama-3.3-70b-versatile"  # Updated model

        # System prompt for intent parsing
        self.system_prompt = """You are a desktop voice assistant.
Decide if the input is dictation or a command.
Return strict JSON:
{ "type": "text"|"command", "intent": "<short label>", "args": {...} }

Examples:
- "Open Chrome" → {"type":"command","intent":"open_app","args":{"app":"Google Chrome"}}
- "Write 'Meeting moved to 3 pm'" → {"type":"text","intent":"dictate","args":{"text":"Meeting moved to 3 pm"}}
- "Search for Python tutorials" → {"type":"command","intent":"search_web","args":{"query":"Python tutorials"}}
"""

    def validate(self) -> bool:
        """Validate that required settings are present"""
        if not self.groq_api_key:
            print("ERROR: GROQ_API_KEY is not set. Please create a .env file.")
            return False
        return True

    def __repr__(self):
        return f"Config(sample_rate={self.sample_rate}, chunk_duration={self.chunk_duration})"


# Global config instance
config = Config()
