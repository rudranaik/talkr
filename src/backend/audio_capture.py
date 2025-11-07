"""
Audio capture module for recording user voice
Uses PyAudio for cross-platform audio recording
"""
import pyaudio
import wave
import threading
import time
from typing import Optional, Callable
import os
import tempfile


class AudioCapture:
    def __init__(self, sample_rate: int = 16000, chunk_size: int = 1024):
        self.sample_rate = sample_rate
        self.chunk_size = chunk_size
        self.channels = 1
        self.format = pyaudio.paInt16

        self.audio = None
        self.stream = None
        self.frames = []
        self.is_recording = False
        self.recording_thread = None

    def initialize(self) -> bool:
        """Initialize PyAudio"""
        try:
            self.audio = pyaudio.PyAudio()
            return True
        except Exception as e:
            print(f"Error initializing audio: {e}")
            return False

    def start_recording(self):
        """Start recording audio"""
        if self.is_recording:
            print("Already recording")
            return

        if self.audio is None:
            if not self.initialize():
                return

        try:
            self.frames = []
            self.is_recording = True

            self.stream = self.audio.open(
                format=self.format,
                channels=self.channels,
                rate=self.sample_rate,
                input=True,
                frames_per_buffer=self.chunk_size
            )

            print("🎤 Recording started... (Press Ctrl+C or your hotkey to stop)")

            # Start recording in a separate thread
            self.recording_thread = threading.Thread(target=self._record)
            self.recording_thread.start()

        except Exception as e:
            print(f"Error starting recording: {e}")
            self.is_recording = False

    def _record(self):
        """Internal recording loop"""
        while self.is_recording:
            try:
                data = self.stream.read(self.chunk_size, exception_on_overflow=False)
                self.frames.append(data)
            except Exception as e:
                print(f"Error reading audio: {e}")
                break

    def stop_recording(self) -> Optional[str]:
        """Stop recording and save to file"""
        if not self.is_recording:
            print("Not currently recording")
            return None

        self.is_recording = False

        # Wait for recording thread to finish
        if self.recording_thread:
            self.recording_thread.join(timeout=2)

        # Close stream
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()

        print("⏹️  Recording stopped")

        # Save to temporary file
        if len(self.frames) == 0:
            print("No audio data recorded")
            return None

        return self._save_to_file()

    def _save_to_file(self) -> Optional[str]:
        """Save recorded audio to a WAV file"""
        try:
            # Create temporary file
            temp_file = tempfile.NamedTemporaryFile(
                delete=False,
                suffix='.wav',
                prefix='talkr_'
            )
            temp_path = temp_file.name
            temp_file.close()

            # Write WAV file
            with wave.open(temp_path, 'wb') as wf:
                wf.setnchannels(self.channels)
                wf.setsampwidth(self.audio.get_sample_size(self.format))
                wf.setframerate(self.sample_rate)
                wf.writeframes(b''.join(self.frames))

            print(f"💾 Audio saved to: {temp_path}")
            return temp_path

        except Exception as e:
            print(f"Error saving audio file: {e}")
            return None

    def cleanup(self):
        """Clean up audio resources"""
        if self.is_recording:
            self.stop_recording()

        if self.audio:
            self.audio.terminate()

    def get_duration(self) -> float:
        """Get duration of current recording in seconds"""
        if len(self.frames) == 0:
            return 0.0
        return len(self.frames) * self.chunk_size / self.sample_rate

    def __del__(self):
        """Destructor to ensure cleanup"""
        self.cleanup()
