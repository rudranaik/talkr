"""
Settings dialog for Talkr - macOS native look and feel
"""

import tkinter as tk
from tkinter import ttk, messagebox
import os
import sys

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

from src.backend.db import DatabaseManager
from src.utils.config import Config


class SettingsDialog:
    """
    User-friendly settings dialog for configuring Talkr
    """

    def __init__(self, on_save_callback=None):
        self.on_save_callback = on_save_callback
        self.db = DatabaseManager()
        self.config = Config()

        # Create main window
        self.root = tk.Tk()
        self.root.title("Talkr Settings")
        self.root.geometry("600x550")
        self.root.resizable(False, False)

        # Set macOS-like appearance
        if sys.platform == "darwin":
            try:
                # Use native macOS appearance
                self.root.tk.call('source', '/System/Library/Frameworks/Tk.framework/Versions/Current/Resources/Scripts/AppearanceThemes.tcl')
            except:
                pass

        # Center window on screen
        self.center_window()

        # Create UI
        self.create_widgets()

        # Load existing settings
        self.load_settings()

    def center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def create_widgets(self):
        """Create all UI widgets"""

        # Main container with padding
        main_frame = ttk.Frame(self.root, padding="20 20 20 20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Title
        title = ttk.Label(
            main_frame,
            text="🎙️ Talkr Settings",
            font=("Helvetica Neue", 24, "bold")
        )
        title.grid(row=0, column=0, columnspan=2, pady=(0, 10))

        subtitle = ttk.Label(
            main_frame,
            text="Configure your voice-first desktop copilot",
            font=("Helvetica Neue", 12)
        )
        subtitle.grid(row=1, column=0, columnspan=2, pady=(0, 20))

        # API Key Section
        api_frame = ttk.LabelFrame(main_frame, text="Groq API Configuration", padding="10 10 10 10")
        api_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 15))

        ttk.Label(api_frame, text="API Key:", font=("Helvetica Neue", 11)).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.api_key_var = tk.StringVar()
        api_key_entry = ttk.Entry(api_frame, textvariable=self.api_key_var, width=50, show="*")
        api_key_entry.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 5))

        api_help = ttk.Label(
            api_frame,
            text="Get your free API key at: https://console.groq.com",
            font=("Helvetica Neue", 9),
            foreground="gray"
        )
        api_help.grid(row=2, column=0, sticky=tk.W)

        # Hotkey Section
        hotkey_frame = ttk.LabelFrame(main_frame, text="Keyboard Shortcut", padding="10 10 10 10")
        hotkey_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 15))

        ttk.Label(hotkey_frame, text="Activation Key:", font=("Helvetica Neue", 11)).grid(row=0, column=0, sticky=tk.W, pady=5)

        hotkey_container = ttk.Frame(hotkey_frame)
        hotkey_container.grid(row=1, column=0, sticky=(tk.W, tk.E))

        # Platform-specific hotkey options
        if sys.platform == "darwin":  # macOS
            default_hotkey = "cmd+space"
            hotkey_options = ["cmd+space", "cmd+shift+space", "ctrl+space", "ctrl+shift+space", "option+space"]
        else:  # Windows and others
            default_hotkey = "ctrl+space"
            hotkey_options = ["ctrl+space", "ctrl+shift+space", "alt+space", "win+space", "ctrl+alt+space"]

        self.hotkey_var = tk.StringVar(value=default_hotkey)
        hotkey_menu = ttk.Combobox(
            hotkey_container,
            textvariable=self.hotkey_var,
            values=hotkey_options,
            width=20,
            state="readonly"
        )
        hotkey_menu.grid(row=0, column=0)

        hotkey_help = ttk.Label(
            hotkey_frame,
            text="Press this key combination to activate voice input",
            font=("Helvetica Neue", 9),
            foreground="gray"
        )
        hotkey_help.grid(row=2, column=0, sticky=tk.W, pady=(5, 0))

        # Audio Settings Section
        audio_frame = ttk.LabelFrame(main_frame, text="Audio Settings", padding="10 10 10 10")
        audio_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 15))

        # Sample Rate
        ttk.Label(audio_frame, text="Sample Rate (Hz):", font=("Helvetica Neue", 11)).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.sample_rate_var = tk.StringVar(value="16000")
        sample_rate_options = ["16000", "22050", "44100", "48000"]
        sample_rate_menu = ttk.Combobox(
            audio_frame,
            textvariable=self.sample_rate_var,
            values=sample_rate_options,
            width=15,
            state="readonly"
        )
        sample_rate_menu.grid(row=0, column=1, sticky=tk.W, padx=(10, 0))

        # Chunk Duration
        ttk.Label(audio_frame, text="Recording Chunk (sec):", font=("Helvetica Neue", 11)).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.chunk_duration_var = tk.StringVar(value="5")
        chunk_options = ["3", "5", "10", "15"]
        chunk_menu = ttk.Combobox(
            audio_frame,
            textvariable=self.chunk_duration_var,
            values=chunk_options,
            width=15,
            state="readonly"
        )
        chunk_menu.grid(row=1, column=1, sticky=tk.W, padx=(10, 0))

        # Silence Timeout
        ttk.Label(audio_frame, text="Silence Timeout (sec):", font=("Helvetica Neue", 11)).grid(row=2, column=0, sticky=tk.W, pady=5)
        self.silence_timeout_var = tk.StringVar(value="1.5")
        silence_options = ["0.5", "1.0", "1.5", "2.0", "3.0"]
        silence_menu = ttk.Combobox(
            audio_frame,
            textvariable=self.silence_timeout_var,
            values=silence_options,
            width=15,
            state="readonly"
        )
        silence_menu.grid(row=2, column=1, sticky=tk.W, padx=(10, 0))

        # Auto-start Section
        autostart_frame = ttk.Frame(main_frame)
        autostart_frame.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 15))

        self.autostart_var = tk.BooleanVar(value=False)
        autostart_check = ttk.Checkbutton(
            autostart_frame,
            text="Launch Talkr automatically when I log in",
            variable=self.autostart_var
        )
        autostart_check.grid(row=0, column=0, sticky=tk.W)

        # Button Section
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=6, column=0, columnspan=2, pady=(10, 0))

        save_button = ttk.Button(
            button_frame,
            text="Save Settings",
            command=self.save_settings,
            width=15
        )
        save_button.grid(row=0, column=0, padx=5)

        cancel_button = ttk.Button(
            button_frame,
            text="Cancel",
            command=self.root.destroy,
            width=15
        )
        cancel_button.grid(row=0, column=1, padx=5)

        test_button = ttk.Button(
            button_frame,
            text="Test API Key",
            command=self.test_api_key,
            width=15
        )
        test_button.grid(row=0, column=2, padx=5)

    def load_settings(self):
        """Load existing settings from database and environment"""
        try:
            # Load API key from environment or database
            api_key = os.getenv('GROQ_API_KEY', '')
            if not api_key:
                api_key = self.db.get_setting('GROQ_API_KEY', '')
            self.api_key_var.set(api_key)

            # Load hotkey with platform-specific default
            default_hotkey = "cmd+space" if sys.platform == "darwin" else "ctrl+space"
            hotkey = self.db.get_setting('HOTKEY', default_hotkey)
            self.hotkey_var.set(hotkey)

            # Load audio settings
            sample_rate = self.db.get_setting('SAMPLE_RATE', '16000')
            self.sample_rate_var.set(sample_rate)

            chunk_duration = self.db.get_setting('CHUNK_DURATION', '5')
            self.chunk_duration_var.set(chunk_duration)

            silence_timeout = self.db.get_setting('SILENCE_TIMEOUT', '1.5')
            self.silence_timeout_var.set(silence_timeout)

            # Load autostart setting
            autostart = self.db.get_setting('AUTOSTART', 'false')
            self.autostart_var.set(autostart.lower() == 'true')

        except Exception as e:
            print(f"Error loading settings: {e}")

    def save_settings(self):
        """Save settings to database and .env file"""
        api_key = self.api_key_var.get().strip()

        # Validate API key
        if not api_key:
            messagebox.showerror(
                "Missing API Key",
                "Please enter your Groq API key.\n\nGet one free at: https://console.groq.com"
            )
            return

        try:
            # Save to database
            self.db.set_setting('GROQ_API_KEY', api_key)
            self.db.set_setting('HOTKEY', self.hotkey_var.get())
            self.db.set_setting('SAMPLE_RATE', self.sample_rate_var.get())
            self.db.set_setting('CHUNK_DURATION', self.chunk_duration_var.get())
            self.db.set_setting('SILENCE_TIMEOUT', self.silence_timeout_var.get())
            self.db.set_setting('AUTOSTART', str(self.autostart_var.get()).lower())

            # Also save to .env file for compatibility
            self.save_to_env_file(api_key)

            messagebox.showinfo(
                "Settings Saved",
                "Your settings have been saved successfully!\n\nTalkr is ready to use."
            )

            # Call callback if provided
            if self.on_save_callback:
                self.on_save_callback()

            self.root.destroy()

        except Exception as e:
            messagebox.showerror(
                "Error Saving Settings",
                f"An error occurred while saving settings:\n\n{str(e)}"
            )

    def save_to_env_file(self, api_key):
        """Save settings to .env file"""
        env_path = os.path.join(os.path.dirname(__file__), '../../.env')

        env_content = f"""# Talkr Configuration
# Auto-generated by Talkr Settings

# REQUIRED: Groq API Key
GROQ_API_KEY={api_key}

# OPTIONAL: Audio Settings
SAMPLE_RATE={self.sample_rate_var.get()}
CHUNK_DURATION={self.chunk_duration_var.get()}
SILENCE_TIMEOUT={self.silence_timeout_var.get()}

# OPTIONAL: Hotkey
HOTKEY={self.hotkey_var.get()}

# Database Path
DB_PATH=talkr.db
"""

        with open(env_path, 'w') as f:
            f.write(env_content)

    def test_api_key(self):
        """Test if the API key is valid"""
        api_key = self.api_key_var.get().strip()

        if not api_key:
            messagebox.showwarning(
                "No API Key",
                "Please enter an API key first."
            )
            return

        # Test the API key with a simple request
        try:
            import requests

            response = requests.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "llama-3.3-70b-versatile",
                    "messages": [{"role": "user", "content": "test"}],
                    "max_tokens": 5
                },
                timeout=10
            )

            if response.status_code == 200:
                messagebox.showinfo(
                    "API Key Valid",
                    "✅ Your API key is valid and working!"
                )
            else:
                messagebox.showerror(
                    "API Key Invalid",
                    f"❌ API key validation failed.\n\nStatus: {response.status_code}\n\nPlease check your API key."
                )
        except Exception as e:
            messagebox.showerror(
                "Connection Error",
                f"Could not connect to Groq API:\n\n{str(e)}\n\nPlease check your internet connection."
            )

    def run(self):
        """Run the settings dialog"""
        self.root.mainloop()

    @staticmethod
    def is_first_time_setup():
        """Check if this is the first time running Talkr"""
        db = DatabaseManager()
        api_key = db.get_setting('GROQ_API_KEY', '')

        # Also check .env file
        env_api_key = os.getenv('GROQ_API_KEY', '')

        return not api_key and not env_api_key


if __name__ == '__main__':
    # Test the settings dialog
    dialog = SettingsDialog()
    dialog.run()
