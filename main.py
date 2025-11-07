#!/usr/bin/env python3
"""
Talkr - Voice-First Desktop Copilot
Main entry point for the application
"""
import sys
import os
import signal
import time
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.utils.config import config
from src.backend.audio_capture import AudioCapture
from src.backend.stt_client import STTClient
from src.backend.llm_client import LLMClient
from src.backend.action_router import ActionRouter
from src.backend.db import Database


class Talkr:
    def __init__(self):
        self.config = config
        self.audio = None
        self.stt = None
        self.llm = None
        self.router = None
        self.db = None
        self.running = True

        # Setup signal handlers
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)

    def signal_handler(self, signum, frame):
        """Handle shutdown signals gracefully"""
        print("\n\n👋 Shutting down Talkr...")
        self.running = False
        if self.audio:
            self.audio.cleanup()
        sys.exit(0)

    def initialize(self) -> bool:
        """Initialize all components"""
        print("🚀 Initializing Talkr...")

        # Validate configuration
        if not self.config.validate():
            return False

        # Initialize database
        print("📊 Setting up database...")
        self.db = Database(self.config.db_path)

        # Initialize audio capture
        print("🎤 Setting up audio capture...")
        self.audio = AudioCapture(sample_rate=self.config.sample_rate)
        if not self.audio.initialize():
            print("❌ Failed to initialize audio")
            return False

        # Initialize STT client
        print("🗣️  Setting up speech-to-text...")
        self.stt = STTClient(
            api_key=self.config.groq_api_key,
            model=self.config.stt_model
        )

        # Initialize LLM client
        print("🧠 Setting up intent parser...")
        self.llm = LLMClient(
            api_key=self.config.groq_api_key,
            model=self.config.llm_model
        )

        # Initialize action router
        print("⚡ Setting up action router...")
        self.router = ActionRouter()

        print("✅ Talkr initialized successfully!\n")
        return True

    def process_audio(self, audio_file_path: str):
        """Process recorded audio through the pipeline"""
        try:
            # Step 1: Transcribe audio
            print("\n🔄 Transcribing audio...")
            transcript_result = self.stt.transcribe(audio_file_path)

            if not transcript_result:
                print("❌ Transcription failed")
                return

            transcript = transcript_result['text']
            language = transcript_result.get('language', 'unknown')

            print(f"📝 Transcript: \"{transcript}\"")
            print(f"🌍 Language: {language}")

            if not transcript.strip():
                print("⚠️  Empty transcript, nothing to do")
                return

            # Step 2: Parse intent
            print("\n🧠 Parsing intent...")
            intent_data = self.llm.parse_intent(
                transcript,
                self.config.system_prompt
            )

            if not intent_data:
                print("❌ Intent parsing failed")
                return

            print(f"🎯 Intent: {intent_data}")

            # Step 3: Execute action
            print("\n⚡ Executing action...")
            success = self.router.execute(intent_data)

            if success:
                print("✅ Action executed successfully")
            else:
                print("❌ Action execution failed")

            # Step 4: Save to database
            self.db.save_transcript(
                text=transcript,
                intent=intent_data.get('intent'),
                action_type=intent_data.get('type')
            )

        except Exception as e:
            print(f"❌ Error processing audio: {e}")
        finally:
            # Clean up temporary audio file
            if os.path.exists(audio_file_path):
                try:
                    os.remove(audio_file_path)
                except Exception as e:
                    print(f"Warning: Could not remove temp file: {e}")

    def run_interactive(self):
        """Run in interactive console mode"""
        print("\n" + "="*60)
        print("🎙️  TALKR - Voice-First Desktop Copilot")
        print("="*60)
        print("\nCommands:")
        print("  - Press ENTER to start recording")
        print("  - Press ENTER again to stop recording")
        print("  - Type 'history' to view recent transcripts")
        print("  - Type 'quit' or Ctrl+C to exit")
        print("\n" + "="*60 + "\n")

        while self.running:
            try:
                command = input("\n👉 Press ENTER to record (or type a command): ").strip().lower()

                if command == 'quit' or command == 'exit':
                    break
                elif command == 'history':
                    self.show_history()
                    continue
                elif command == 'help':
                    self.show_help()
                    continue

                # Start recording
                self.audio.start_recording()

                # Wait for user to press Enter to stop
                input()

                # Stop recording and get file path
                audio_file = self.audio.stop_recording()

                if audio_file:
                    duration = self.audio.get_duration()
                    print(f"⏱️  Duration: {duration:.2f}s")

                    # Process the audio
                    self.process_audio(audio_file)
                else:
                    print("⚠️  No audio recorded")

            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Error: {e}")

        print("\n👋 Goodbye!")

    def show_history(self):
        """Show recent transcripts from database"""
        print("\n" + "="*60)
        print("📜 Recent History")
        print("="*60)

        transcripts = self.db.get_transcripts(limit=10)

        if not transcripts:
            print("No history yet.")
            return

        for t in transcripts:
            print(f"\n[{t['created_at']}]")
            print(f"  Text: {t['text']}")
            print(f"  Intent: {t['intent']} ({t['action_type']})")

    def show_help(self):
        """Show help information"""
        print("\n" + "="*60)
        print("📖 Help")
        print("="*60)
        print("\nTalkr is a voice-first desktop copilot that:")
        print("  1. Listens to your voice")
        print("  2. Transcribes it using Groq Whisper")
        print("  3. Understands your intent using Groq LLM")
        print("  4. Either types the text or executes commands")
        print("\nSupported commands:")
        print("  - 'Open [app name]' - Opens an application")
        print("  - 'Search for [query]' - Searches the web")
        print("  - Any text - Will be typed into active window")
        print("\nConsole commands:")
        print("  - 'history' - View recent transcripts")
        print("  - 'help' - Show this help")
        print("  - 'quit' - Exit Talkr")


def main():
    """Main entry point"""
    app = Talkr()

    if not app.initialize():
        print("❌ Failed to initialize Talkr")
        sys.exit(1)

    app.run_interactive()


if __name__ == "__main__":
    main()
