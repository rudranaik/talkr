"""
Action router for executing commands based on parsed intent
Supports text insertion, app launching, web search, etc.
"""
import subprocess
import platform
import webbrowser
from typing import Dict, Any, Optional
import pyautogui
import time


class ActionRouter:
    def __init__(self):
        self.os_type = platform.system()  # 'Darwin', 'Windows', 'Linux'

    def execute(self, intent_data: Dict[str, Any]) -> bool:
        """
        Execute action based on parsed intent

        Args:
            intent_data: Parsed intent from LLM
                Format: {"type": "text"|"command", "intent": "<label>", "args": {...}}

        Returns:
            True if action executed successfully, False otherwise
        """
        try:
            action_type = intent_data.get('type')
            intent = intent_data.get('intent')
            args = intent_data.get('args', {})

            if action_type == 'text':
                return self._handle_text(intent, args)
            elif action_type == 'command':
                return self._handle_command(intent, args)
            else:
                print(f"Unknown action type: {action_type}")
                return False

        except Exception as e:
            print(f"Error executing action: {e}")
            return False

    def _handle_text(self, intent: str, args: Dict[str, Any]) -> bool:
        """Handle text/dictation actions"""
        text = args.get('text', '')

        if not text:
            print("No text to insert")
            return False

        print(f"✍️  Typing: {text}")

        # Small delay to allow user to focus on target window
        time.sleep(0.5)

        # Type the text
        pyautogui.write(text, interval=0.01)

        return True

    def _handle_command(self, intent: str, args: Dict[str, Any]) -> bool:
        """Handle command actions"""
        if intent == 'open_app':
            return self._open_app(args.get('app', ''))
        elif intent == 'search_web':
            return self._search_web(args.get('query', ''))
        elif intent == 'type_text':
            return self._type_text(args.get('text', ''))
        elif intent == 'system_command':
            return self._run_system_command(args.get('command', ''))
        else:
            print(f"Unknown command intent: {intent}")
            return False

    def _open_app(self, app_name: str) -> bool:
        """Open an application by name"""
        if not app_name:
            print("No app name provided")
            return False

        print(f"🚀 Opening app: {app_name}")

        try:
            if self.os_type == 'Darwin':  # macOS
                subprocess.run(['open', '-a', app_name], check=True)
            elif self.os_type == 'Windows':
                subprocess.run(['start', app_name], shell=True, check=True)
            elif self.os_type == 'Linux':
                subprocess.run([app_name.lower()], check=True)
            else:
                print(f"Unsupported OS: {self.os_type}")
                return False

            return True

        except subprocess.CalledProcessError as e:
            print(f"Error opening app: {e}")
            return False

    def _search_web(self, query: str) -> bool:
        """Open browser with search query"""
        if not query:
            print("No search query provided")
            return False

        print(f"🔍 Searching web: {query}")

        try:
            search_url = f"https://www.google.com/search?q={query}"
            webbrowser.open(search_url)
            return True

        except Exception as e:
            print(f"Error opening browser: {e}")
            return False

    def _type_text(self, text: str) -> bool:
        """Simulate typing text"""
        if not text:
            print("No text to type")
            return False

        print(f"⌨️  Typing: {text}")

        try:
            time.sleep(0.5)  # Delay to allow focus
            pyautogui.write(text, interval=0.01)
            return True

        except Exception as e:
            print(f"Error typing text: {e}")
            return False

    def _run_system_command(self, command: str) -> bool:
        """Run a system command (restricted for security)"""
        # This is intentionally limited for security
        # In a production app, this should be heavily sandboxed

        print(f"⚠️  System command execution is restricted for security")
        print(f"Command requested: {command}")
        return False
