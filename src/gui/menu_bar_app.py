"""
macOS Menu Bar Application for Talkr
"""

import rumps
import threading
import os
import sys

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

from src.backend.audio_capture import AudioCapture
from src.backend.stt_client import STTClient
from src.backend.llm_client import LLMClient
from src.backend.action_router import ActionRouter
from src.backend.db import DatabaseManager
from src.utils.config import Config
from src.gui.settings_dialog import SettingsDialog


class TalkrMenuBarApp(rumps.App):
    """
    macOS Menu Bar Application for Talkr
    Provides easy access to voice input and settings
    """

    def __init__(self):
        super(TalkrMenuBarApp, self).__init__(
            name="Talkr",
            title="🎙️",
            quit_button=None  # We'll create our own quit button
        )

        # Initialize components
        self.db = DatabaseManager()
        self.config = None
        self.audio_capture = None
        self.stt_client = None
        self.llm_client = None
        self.action_router = None

        # Recording state
        self.is_recording = False
        self.is_listening = False

        # Menu items
        self.menu = [
            rumps.MenuItem("Start Listening", callback=self.toggle_listening),
            rumps.MenuItem("Start Recording", callback=self.start_recording),
            rumps.MenuItem("Stop Recording", callback=self.stop_recording),
            None,  # Separator
            rumps.MenuItem("Settings", callback=self.open_settings),
            rumps.MenuItem("View History", callback=self.view_history),
            None,  # Separator
            rumps.MenuItem("About Talkr", callback=self.show_about),
            rumps.MenuItem("Quit Talkr", callback=self.quit_app)
        ]

        # Disable stop recording initially
        self.menu["Stop Recording"].set_callback(None)

        # Check if setup is needed
        if SettingsDialog.is_first_time_setup():
            rumps.notification(
                title="Welcome to Talkr!",
                subtitle="First-time setup required",
                message="Click on the Talkr icon and select Settings to get started.",
                sound=True
            )

        # Try to initialize Talkr components
        self.initialize_components()

    def initialize_components(self):
        """Initialize Talkr backend components"""
        try:
            # Reload config from database
            api_key = self.db.get_setting('GROQ_API_KEY', '')
            if not api_key:
                api_key = os.getenv('GROQ_API_KEY', '')

            if not api_key:
                self.title = "🎙️❌"
                return False

            # Set environment variables from database
            os.environ['GROQ_API_KEY'] = api_key
            os.environ['SAMPLE_RATE'] = self.db.get_setting('SAMPLE_RATE', '16000')
            os.environ['CHUNK_DURATION'] = self.db.get_setting('CHUNK_DURATION', '5')
            os.environ['SILENCE_TIMEOUT'] = self.db.get_setting('SILENCE_TIMEOUT', '1.5')
            os.environ['HOTKEY'] = self.db.get_setting('HOTKEY', 'cmd+space')

            # Initialize components
            self.config = Config()
            self.audio_capture = AudioCapture()
            self.stt_client = STTClient(api_key)
            self.llm_client = LLMClient(api_key)
            self.action_router = ActionRouter()

            self.title = "🎙️"
            return True

        except Exception as e:
            print(f"Error initializing components: {e}")
            self.title = "🎙️❌"
            return False

    @rumps.clicked("Start Listening")
    def toggle_listening(self, _):
        """Toggle continuous listening mode"""
        if not self.stt_client:
            rumps.alert(
                title="Talkr Not Configured",
                message="Please configure Talkr in Settings first.",
                ok="Open Settings"
            )
            self.open_settings(_)
            return

        if not self.is_listening:
            self.is_listening = True
            self.menu["Start Listening"].title = "Stop Listening"
            self.title = "🎙️🔴"

            rumps.notification(
                title="Talkr Listening",
                subtitle="Voice input active",
                message="Speak naturally. Talkr will transcribe and execute your commands.",
                sound=True
            )

            # Start listening in background thread
            threading.Thread(target=self.continuous_listening, daemon=True).start()
        else:
            self.is_listening = False
            self.menu["Start Listening"].title = "Start Listening"
            self.title = "🎙️"

            rumps.notification(
                title="Talkr Stopped",
                subtitle="Voice input inactive",
                message="Click 'Start Listening' to resume.",
                sound=False
            )

    def continuous_listening(self):
        """Continuously listen and process voice input"""
        while self.is_listening:
            try:
                # Record audio
                audio_file = self.audio_capture.record_audio()

                if not audio_file or not os.path.exists(audio_file):
                    continue

                # Transcribe
                result = self.stt_client.transcribe(audio_file)
                text = result.get('text', '').strip()

                if not text:
                    continue

                print(f"[Transcribed] {text}")

                # Parse intent
                intent = self.llm_client.parse_intent(text)

                # Execute action
                self.action_router.execute(intent)

                # Save to database
                self.db.insert_transcript(
                    text=text,
                    intent=str(intent),
                    action_type=intent.get('type', 'unknown')
                )

                # Cleanup
                if os.path.exists(audio_file):
                    os.remove(audio_file)

            except Exception as e:
                print(f"Error in continuous listening: {e}")
                continue

    @rumps.clicked("Start Recording")
    def start_recording(self, _):
        """Start manual recording"""
        if not self.stt_client:
            rumps.alert(
                title="Talkr Not Configured",
                message="Please configure Talkr in Settings first.",
                ok="Open Settings"
            )
            self.open_settings(_)
            return

        self.is_recording = True
        self.menu["Start Recording"].set_callback(None)
        self.menu["Stop Recording"].set_callback(self.stop_recording)
        self.title = "🎙️🔴"

        rumps.notification(
            title="Recording Started",
            subtitle="Speak now",
            message="Click 'Stop Recording' when done.",
            sound=True
        )

        # Start recording in background
        self.recording_thread = threading.Thread(target=self._record_audio, daemon=True)
        self.recording_thread.start()

    def _record_audio(self):
        """Background recording thread"""
        try:
            self.current_audio_file = self.audio_capture.record_audio()
        except Exception as e:
            print(f"Recording error: {e}")
            self.is_recording = False
            self.title = "🎙️"

    @rumps.clicked("Stop Recording")
    def stop_recording(self, _):
        """Stop manual recording and process"""
        if not self.is_recording:
            return

        self.is_recording = False
        self.menu["Start Recording"].set_callback(self.start_recording)
        self.menu["Stop Recording"].set_callback(None)
        self.title = "🎙️"

        # Wait for recording to finish
        if hasattr(self, 'recording_thread'):
            self.recording_thread.join(timeout=2)

        # Process the recording
        threading.Thread(target=self._process_recording, daemon=True).start()

    def _process_recording(self):
        """Process recorded audio"""
        try:
            if not hasattr(self, 'current_audio_file') or not self.current_audio_file:
                rumps.alert(
                    title="Recording Error",
                    message="No audio was recorded."
                )
                return

            audio_file = self.current_audio_file

            # Transcribe
            result = self.stt_client.transcribe(audio_file)
            text = result.get('text', '').strip()

            if not text:
                rumps.alert(
                    title="No Speech Detected",
                    message="Could not detect any speech in the recording."
                )
                return

            print(f"[Transcribed] {text}")

            # Parse intent
            intent = self.llm_client.parse_intent(text)

            # Execute action
            self.action_router.execute(intent)

            # Save to database
            self.db.insert_transcript(
                text=text,
                intent=str(intent),
                action_type=intent.get('type', 'unknown')
            )

            # Show success notification
            action_type = intent.get('type', 'unknown')
            rumps.notification(
                title="Command Executed",
                subtitle=f"Type: {action_type}",
                message=text[:100],
                sound=False
            )

            # Cleanup
            if os.path.exists(audio_file):
                os.remove(audio_file)

        except Exception as e:
            rumps.alert(
                title="Processing Error",
                message=f"Error processing recording:\n\n{str(e)}"
            )

    @rumps.clicked("Settings")
    def open_settings(self, _):
        """Open settings dialog"""
        # Settings dialog needs to run in main thread
        import subprocess
        python_exe = sys.executable

        settings_script = os.path.join(
            os.path.dirname(__file__),
            'settings_dialog.py'
        )

        # Run settings dialog as separate process
        subprocess.Popen([python_exe, settings_script])

        # Re-initialize components after settings might have changed
        rumps.Timer(self.reload_settings, 2).start()

    def reload_settings(self, _):
        """Reload settings after dialog is closed"""
        self.initialize_components()

    @rumps.clicked("View History")
    def view_history(self, _):
        """View recent transcript history"""
        try:
            history = self.db.get_recent_transcripts(10)

            if not history:
                rumps.alert(
                    title="No History",
                    message="No transcripts found yet.\n\nStart using Talkr to build your history!"
                )
                return

            # Format history
            history_text = "\n\n".join([
                f"[{i+1}] {entry['text'][:100]}{'...' if len(entry['text']) > 100 else ''}"
                for i, entry in enumerate(history)
            ])

            rumps.alert(
                title="Recent Transcripts",
                message=history_text
            )

        except Exception as e:
            rumps.alert(
                title="Error",
                message=f"Could not load history:\n\n{str(e)}"
            )

    @rumps.clicked("About Talkr")
    def show_about(self, _):
        """Show about dialog"""
        rumps.alert(
            title="About Talkr",
            message="Talkr - Voice-First Desktop Copilot\n\n"
                    "Version: 1.0.0\n"
                    "Powered by Groq AI\n\n"
                    "Hands-free control of your computer through natural speech.\n\n"
                    "© 2025 Talkr Project"
        )

    @rumps.clicked("Quit Talkr")
    def quit_app(self, _):
        """Quit the application"""
        self.is_listening = False
        self.is_recording = False
        rumps.quit_application()


def main():
    """Main entry point for menu bar app"""
    app = TalkrMenuBarApp()
    app.run()


if __name__ == '__main__':
    main()
