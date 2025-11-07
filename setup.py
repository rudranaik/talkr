"""
py2app setup script for Talkr
Builds a standalone macOS application bundle
"""

from setuptools import setup

APP = ['talkr_app.py']
DATA_FILES = []
OPTIONS = {
    'argv_emulation': False,
    'iconfile': None,  # Add icon file path here if you have one
    'plist': {
        'CFBundleName': 'Talkr',
        'CFBundleDisplayName': 'Talkr',
        'CFBundleIdentifier': 'com.talkr.app',
        'CFBundleVersion': '1.0.0',
        'CFBundleShortVersionString': '1.0.0',
        'LSUIElement': True,  # Run as background app (no dock icon)
        'NSMicrophoneUsageDescription': 'Talkr needs microphone access to transcribe your voice commands.',
        'NSAppleEventsUsageDescription': 'Talkr needs to control other applications to execute your commands.',
    },
    'packages': [
        'src',
        'rumps',
        'pyaudio',
        'requests',
        'pynput',
        'pyautogui',
        'keyboard',
        'tkinter',
    ],
    'includes': [
        'sqlite3',
        'threading',
        'subprocess',
        'json',
        'os',
        'sys',
    ],
}

setup(
    name='Talkr',
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
