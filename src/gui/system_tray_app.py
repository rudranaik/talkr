"""
Windows System Tray Application for Talkr
"""

import pystray
from pystray import MenuItem as item
from PIL import Image, ImageDraw
import threading
import os
import sys
import subprocess

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

from src.backend.audio_capture import AudioCapture
from src.backend.stt_client import STTClient
from src.backend.llm_client import LLMClient
from src.backend.action_router import ActionRouter
from src.backend.db import DatabaseManager
from src.utils.config import Config
from src.gui.settings_dialog import SettingsDialog


class TalkrSystemTrayApp:
    """
    Windows System Tray Application for Talkr
    Provides easy access to voice input and settings
    """

    def __init__(self):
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

        # Create icon
        self.icon = self.create_icon()

        # Try to initialize Talkr components
        self.initialize_components()

    def create_icon_image(self):
        """Create a simple microphone icon"""
        # Create an image for the icon
        width = 64
        height = 64
        color1 = (52, 152, 219)  # Blue
        color2 = (255, 255, 255)  # White

        image = Image.new('RGB', (width, height), color2)
        dc = ImageDraw.Draw(image)

        # Draw a simple microphone shape
        # Microphone body
        dc.ellipse([20, 10, 44, 40], fill=color1)
        # Microphone stand
        dc.rectangle([30, 40, 34, 50], fill=color1)
        dc.rectangle([20, 50, 44, 54], fill=color1)

        return image

    def create_icon(self):
        """Create the system tray icon"""
        return pystray.Icon(
            "Talkr",
            self.create_icon_image(),
            "Talkr - Voice-First Desktop Copilot",
            menu=pystray.Menu(
                item('Start Listening', self.toggle_listening, default=True),
                item('Start Recording', self.start_recording),
                item('Stop Recording', self.stop_recording, enabled=False),
                pystray.Menu.SEPARATOR,
                item('Settings', self.open_settings),
                item('View History', self.view_history),
                pystray.Menu.SEPARATOR,
                item('About Talkr', self.show_about),
                item('Quit Talkr', self.quit_app)
            )
        )

    def initialize_components(self):
        """Initialize Talkr backend components"""
        try:
            # Reload config from database
            api_key = self.db.get_setting('GROQ_API_KEY', '')
            if not api_key:
                api_key = os.getenv('GROQ_API_KEY', '')

            if not api_key:
                self.show_notification(
                    "Talkr Setup Required",
                    "Please configure your API key in Settings"
                )
                return False

            # Set environment variables from database
            os.environ['GROQ_API_KEY'] = api_key
            os.environ['SAMPLE_RATE'] = self.db.get_setting('SAMPLE_RATE', '16000')
            os.environ['CHUNK_DURATION'] = self.db.get_setting('CHUNK_DURATION', '5')
            os.environ['SILENCE_TIMEOUT'] = self.db.get_setting('SILENCE_TIMEOUT', '1.5')
            os.environ['HOTKEY'] = self.db.get_setting('HOTKEY', 'ctrl+space')

            # Initialize components
            self.config = Config()
            self.audio_capture = AudioCapture()
            self.stt_client = STTClient(api_key)
            self.llm_client = LLMClient(api_key)
            self.action_router = ActionRouter()

            return True

        except Exception as e:
            print(f"Error initializing components: {e}")
            return False

    def show_notification(self, title, message):
        """Show a system notification"""
        try:
            if self.icon:
                self.icon.notify(message, title)
        except Exception as e:
            print(f"Notification error: {e}")

    def toggle_listening(self, icon, item):
        """Toggle continuous listening mode"""
        if not self.stt_client:
            self.show_notification(
                "Talkr Not Configured",
                "Please configure Talkr in Settings first."
            )
            self.open_settings(icon, item)
            return

        if not self.is_listening:
            self.is_listening = True
            self.show_notification(
                "Talkr Listening",
                "Voice input active. Speak naturally."
            )

            # Update menu
            self.update_menu_listening(True)

            # Start listening in background thread
            threading.Thread(target=self.continuous_listening, daemon=True).start()
        else:
            self.is_listening = False
            self.show_notification(
                "Talkr Stopped",
                "Voice input inactive."
            )

            # Update menu
            self.update_menu_listening(False)

    def update_menu_listening(self, is_listening):
        """Update menu to reflect listening state"""
        if is_listening:
            menu_items = [
                item('Stop Listening', self.toggle_listening, default=True),
                item('Start Recording', self.start_recording, enabled=False),
                item('Stop Recording', self.stop_recording, enabled=False),
                pystray.Menu.SEPARATOR,
                item('Settings', self.open_settings),
                item('View History', self.view_history),
                pystray.Menu.SEPARATOR,
                item('About Talkr', self.show_about),
                item('Quit Talkr', self.quit_app)
            ]
        else:
            menu_items = [
                item('Start Listening', self.toggle_listening, default=True),
                item('Start Recording', self.start_recording),
                item('Stop Recording', self.stop_recording, enabled=False),
                pystray.Menu.SEPARATOR,
                item('Settings', self.open_settings),
                item('View History', self.view_history),
                pystray.Menu.SEPARATOR,
                item('About Talkr', self.show_about),
                item('Quit Talkr', self.quit_app)
            ]

        self.icon.menu = pystray.Menu(*menu_items)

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

    def start_recording(self, icon, item):
        """Start manual recording"""
        if not self.stt_client:
            self.show_notification(
                "Talkr Not Configured",
                "Please configure Talkr in Settings first."
            )
            self.open_settings(icon, item)
            return

        self.is_recording = True

        # Update menu
        menu_items = [
            item('Start Listening', self.toggle_listening, enabled=False),
            item('Start Recording', self.start_recording, enabled=False),
            item('Stop Recording', self.stop_recording),
            pystray.Menu.SEPARATOR,
            item('Settings', self.open_settings),
            item('View History', self.view_history),
            pystray.Menu.SEPARATOR,
            item('About Talkr', self.show_about),
            item('Quit Talkr', self.quit_app)
        ]
        self.icon.menu = pystray.Menu(*menu_items)

        self.show_notification(
            "Recording Started",
            "Speak now. Click 'Stop Recording' when done."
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

    def stop_recording(self, icon, item):
        """Stop manual recording and process"""
        if not self.is_recording:
            return

        self.is_recording = False

        # Update menu back to normal
        menu_items = [
            item('Start Listening', self.toggle_listening, default=True),
            item('Start Recording', self.start_recording),
            item('Stop Recording', self.stop_recording, enabled=False),
            pystray.Menu.SEPARATOR,
            item('Settings', self.open_settings),
            item('View History', self.view_history),
            pystray.Menu.SEPARATOR,
            item('About Talkr', self.show_about),
            item('Quit Talkr', self.quit_app)
        ]
        self.icon.menu = pystray.Menu(*menu_items)

        # Wait for recording to finish
        if hasattr(self, 'recording_thread'):
            self.recording_thread.join(timeout=2)

        # Process the recording
        threading.Thread(target=self._process_recording, daemon=True).start()

    def _process_recording(self):
        """Process recorded audio"""
        try:
            if not hasattr(self, 'current_audio_file') or not self.current_audio_file:
                self.show_notification(
                    "Recording Error",
                    "No audio was recorded."
                )
                return

            audio_file = self.current_audio_file

            # Transcribe
            result = self.stt_client.transcribe(audio_file)
            text = result.get('text', '').strip()

            if not text:
                self.show_notification(
                    "No Speech Detected",
                    "Could not detect any speech in the recording."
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
            self.show_notification(
                "Command Executed",
                f"Type: {action_type}\n{text[:50]}..."
            )

            # Cleanup
            if os.path.exists(audio_file):
                os.remove(audio_file)

        except Exception as e:
            self.show_notification(
                "Processing Error",
                f"Error processing recording: {str(e)}"
            )

    def open_settings(self, icon, item):
        """Open settings dialog"""
        # Run settings dialog in a separate thread
        def run_settings():
            try:
                def on_save():
                    print("Settings saved!")
                    # Re-initialize components
                    self.initialize_components()

                dialog = SettingsDialog(on_save_callback=on_save)
                dialog.run()
            except Exception as e:
                print(f"Error opening settings: {e}")

        threading.Thread(target=run_settings, daemon=True).start()

    def view_history(self, icon, item):
        """View recent transcript history"""
        try:
            history = self.db.get_recent_transcripts(10)

            if not history:
                self.show_notification(
                    "No History",
                    "No transcripts found yet. Start using Talkr!"
                )
                return

            # Format history and print to console
            print("\n" + "=" * 60)
            print("Recent Transcripts")
            print("=" * 60)
            for i, entry in enumerate(history):
                print(f"[{i+1}] {entry['text'][:100]}{'...' if len(entry['text']) > 100 else ''}")
            print("=" * 60 + "\n")

            self.show_notification(
                "History",
                f"Showing {len(history)} recent transcripts in console."
            )

        except Exception as e:
            self.show_notification(
                "Error",
                f"Could not load history: {str(e)}"
            )

    def show_about(self, icon, item):
        """Show about information"""
        self.show_notification(
            "About Talkr",
            "Talkr v1.0.0 - Voice-First Desktop Copilot\nPowered by Groq AI"
        )
        print("\n" + "=" * 60)
        print("Talkr - Voice-First Desktop Copilot")
        print("=" * 60)
        print("Version: 1.0.0")
        print("Powered by Groq AI")
        print("© 2025 Talkr Project")
        print("=" * 60 + "\n")

    def quit_app(self, icon, item):
        """Quit the application"""
        self.is_listening = False
        self.is_recording = False
        icon.stop()

    def run(self):
        """Run the system tray app"""
        # Check if first-time setup is needed
        if SettingsDialog.is_first_time_setup():
            print("\n" + "=" * 60)
            print("Welcome to Talkr!")
            print("=" * 60)
            print("First-time setup required.")
            print("Opening settings dialog...")
            print("=" * 60 + "\n")

            # Show settings dialog in main thread before starting icon
            def on_save():
                print("Settings saved! Starting Talkr...")
                self.initialize_components()

            dialog = SettingsDialog(on_save_callback=on_save)

            # Run settings in a thread and start icon after
            def delayed_start():
                import time
                time.sleep(1)
                self.icon.run()

            threading.Thread(target=delayed_start, daemon=True).start()
            dialog.run()
        else:
            print("\n" + "=" * 60)
            print("Talkr is running in your system tray!")
            print("=" * 60)
            print("Look for the microphone icon in your system tray.")
            print("Right-click the icon to access options.")
            print("=" * 60 + "\n")
            self.icon.run()


def main():
    """Main entry point for system tray app"""
    app = TalkrSystemTrayApp()
    app.run()


if __name__ == '__main__':
    main()
