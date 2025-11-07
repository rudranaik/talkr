"""
LLM client for intent parsing using Groq API
"""
import requests
import json
from typing import Optional, Dict, Any


class LLMClient:
    def __init__(self, api_key: str, model: str = "llama-3.3-70b-versatile"):
        self.api_key = api_key
        self.model = model
        self.url = "https://api.groq.com/openai/v1/chat/completions"

    def parse_intent(self, transcript: str, system_prompt: str) -> Optional[Dict[str, Any]]:
        """
        Parse user intent from transcript using Groq LLM

        Args:
            transcript: Transcribed text from user
            system_prompt: System prompt for the LLM

        Returns:
            Dictionary with parsed intent or None on error
            Format: {"type": "text"|"command", "intent": "<label>", "args": {...}}
        """
        try:
            payload = {
                "model": self.model,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": transcript}
                ],
                "temperature": 0.2,
                "response_format": {"type": "json_object"}
            }

            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }

            response = requests.post(
                self.url,
                headers=headers,
                json=payload,
                timeout=30
            )

            response.raise_for_status()
            result = response.json()

            # Extract the message content
            content = result['choices'][0]['message']['content']

            # Parse JSON response
            intent_data = json.loads(content)

            # Validate response format
            if 'type' not in intent_data or 'intent' not in intent_data:
                print(f"Invalid intent format: {intent_data}")
                return None

            return intent_data

        except requests.exceptions.RequestException as e:
            print(f"Error calling Groq LLM API: {e}")
            if hasattr(e.response, 'text'):
                print(f"Response: {e.response.text}")
            return None
        except json.JSONDecodeError as e:
            print(f"Error parsing LLM response as JSON: {e}")
            return None
        except Exception as e:
            print(f"Unexpected error in LLM: {e}")
            return None
