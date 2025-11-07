#!/usr/bin/env python3
"""
Talkr - Voice-First Desktop Copilot
Main application launcher for Windows

This is the entry point for the Talkr Windows application.
It handles first-time setup and launches the system tray app.
"""

import sys
import os
import subprocess

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from src.backend.db import DatabaseManager
from src.gui.settings_dialog import SettingsDialog


def check_dependencies():
    """Check if required dependencies are installed"""
    missing_deps = []

    try:
        import pystray
    except ImportError:
        missing_deps.append('pystray')

    try:
        from PIL import Image
    except ImportError:
        missing_deps.append('Pillow')

    try:
        import pyaudio
    except ImportError:
        missing_deps.append('pyaudio')

    try:
        import requests
    except ImportError:
        missing_deps.append('requests')

    if missing_deps:
        print("❌ Missing dependencies:")
        for dep in missing_deps:
            print(f"   - {dep}")
        print("\nPlease install dependencies with:")
        print("   pip install -r requirements.txt")
        print("\nFor Windows, you may also need to install PyAudio separately:")
        print("   pip install pipwin")
        print("   pipwin install pyaudio")
        return False

    return True


def check_permissions():
    """Check if required permissions are granted"""
    # On Windows, microphone permissions are handled at the OS level
    # Users will be prompted when PyAudio tries to access the microphone
    pass


def main():
    """Main entry point for Talkr"""

    print("=" * 60)
    print("🎙️  Talkr - Voice-First Desktop Copilot")
    print("=" * 60)
    print()

    # Check dependencies
    print("Checking dependencies...")
    if not check_dependencies():
        input("\nPress Enter to exit...")
        sys.exit(1)
    print("✅ All dependencies installed")
    print()

    # Check if first-time setup is needed
    db = DatabaseManager()
    api_key = db.get_setting('GROQ_API_KEY', '')
    env_api_key = os.getenv('GROQ_API_KEY', '')

    is_first_time = not api_key and not env_api_key

    if is_first_time:
        print("👋 Welcome to Talkr!")
        print("=" * 60)
        print()
        print("It looks like this is your first time running Talkr.")
        print("Let's get you set up with a quick configuration.")
        print()
        print("You'll need:")
        print("  • A Groq API key (free at https://console.groq.com)")
        print("  • Microphone permissions (you'll be prompted)")
        print()
        print("Opening settings dialog...")
        print()

        # Show settings dialog
        def on_save():
            print("✅ Settings saved!")
            print("Starting Talkr...")

        dialog = SettingsDialog(on_save_callback=on_save)
        dialog.run()

        # Check if settings were saved
        api_key = db.get_setting('GROQ_API_KEY', '')
        if not api_key:
            print()
            print("❌ Setup cancelled or incomplete.")
            print("   Talkr requires an API key to function.")
            print("   Run this app again when you're ready to set up.")
            input("\nPress Enter to exit...")
            sys.exit(0)

    else:
        print("✅ Configuration found")
        print("Starting Talkr...")
        print()

    # Launch system tray app
    print("=" * 60)
    print("Talkr is now running in your system tray!")
    print("=" * 60)
    print()
    print("Look for the 🎙️ icon in your system tray (bottom-right corner)")
    print()
    print("Quick tips:")
    print("  • Right-click the icon to see available options")
    print("  • Use 'Start Listening' for hands-free voice input")
    print("  • Use 'Start Recording' for manual voice commands")
    print("  • Check 'Settings' to update your configuration")
    print()
    print("Press Ctrl+C to quit (or use 'Quit Talkr' from tray menu)")
    print("=" * 60)
    print()

    try:
        # Import and run system tray app
        from src.gui.system_tray_app import TalkrSystemTrayApp

        app = TalkrSystemTrayApp()
        app.run()

    except KeyboardInterrupt:
        print("\n\nTalkr shutting down...")
        print("Goodbye! 👋")
        sys.exit(0)

    except Exception as e:
        print(f"\n❌ Error starting Talkr: {e}")
        print("\nTroubleshooting:")
        print("  1. Make sure you have an active internet connection")
        print("  2. Check that your API key is valid in Settings")
        print("  3. Grant microphone permissions when prompted")
        print("  4. Try running: pip install -r requirements.txt")
        print("  5. For PyAudio issues, try: pipwin install pyaudio")
        input("\nPress Enter to exit...")
        sys.exit(1)


if __name__ == '__main__':
    main()
