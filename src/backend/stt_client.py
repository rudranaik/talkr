"""
Speech-to-Text client using Groq Whisper API
"""
import requests
from typing import Optional, Dict, Any
import os


class STTClient:
    def __init__(self, api_key: str, model: str = "whisper-large-v3-turbo"):
        self.api_key = api_key
        self.model = model
        self.url = "https://api.groq.com/openai/v1/audio/transcriptions"

    def transcribe(self, audio_file_path: str) -> Optional[Dict[str, Any]]:
        """
        Transcribe audio file using Groq Whisper API

        Args:
            audio_file_path: Path to audio file (WAV format)

        Returns:
            Dictionary with transcription result or None on error
        """
        if not os.path.exists(audio_file_path):
            print(f"Error: Audio file not found: {audio_file_path}")
            return None

        try:
            with open(audio_file_path, 'rb') as audio_file:
                files = {
                    'file': (os.path.basename(audio_file_path), audio_file, 'audio/wav')
                }
                data = {
                    'model': self.model,
                    'response_format': 'json'
                }
                headers = {
                    'Authorization': f'Bearer {self.api_key}'
                }

                response = requests.post(
                    self.url,
                    headers=headers,
                    files=files,
                    data=data,
                    timeout=30
                )

                response.raise_for_status()
                result = response.json()

                return {
                    'text': result.get('text', ''),
                    'language': result.get('language', 'unknown'),
                    'duration': result.get('duration', 0)
                }

        except requests.exceptions.RequestException as e:
            print(f"Error calling Groq STT API: {e}")
            if hasattr(e.response, 'text'):
                print(f"Response: {e.response.text}")
            return None
        except Exception as e:
            print(f"Unexpected error in STT: {e}")
            return None

    def transcribe_bytes(self, audio_bytes: bytes, filename: str = "audio.wav") -> Optional[Dict[str, Any]]:
        """
        Transcribe audio from bytes

        Args:
            audio_bytes: Audio data as bytes
            filename: Filename to use in the request

        Returns:
            Dictionary with transcription result or None on error
        """
        try:
            files = {
                'file': (filename, audio_bytes, 'audio/wav')
            }
            data = {
                'model': self.model,
                'response_format': 'json'
            }
            headers = {
                'Authorization': f'Bearer {self.api_key}'
            }

            response = requests.post(
                self.url,
                headers=headers,
                files=files,
                data=data,
                timeout=30
            )

            response.raise_for_status()
            result = response.json()

            return {
                'text': result.get('text', ''),
                'language': result.get('language', 'unknown'),
                'duration': result.get('duration', 0)
            }

        except requests.exceptions.RequestException as e:
            print(f"Error calling Groq STT API: {e}")
            if hasattr(e.response, 'text'):
                print(f"Response: {e.response.text}")
            return None
        except Exception as e:
            print(f"Unexpected error in STT: {e}")
            return None
