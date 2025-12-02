"""
Audio handler module to manage microphone input with fallback support.
Handles both PyAudio and sounddevice backends.
"""

import speech_recognition as sr
import sounddevice as sd
import numpy as np
from scipy.io import wavfile
import io
import tempfile
import os


def record_audio_with_sounddevice(duration=5, samplerate=44100):
    """
    Record audio using sounddevice (doesn't require PortAudio DLL)
    
    Args:
        duration: Recording duration in seconds
        samplerate: Sample rate for recording
        
    Returns:
        audio_data: numpy array of audio data
        samplerate: Sample rate used
    """
    try:
        print("Recording with sounddevice...")
        audio_data = sd.rec(int(samplerate * duration), samplerate=samplerate, channels=1, dtype='float32')
        sd.wait()  # Wait for recording to complete
        return audio_data, samplerate
    except (KeyboardInterrupt, TimeoutError) as e:
        print(f"Recording interrupted or timed out: {e}")
        return None, None
    except Exception as e:
        print(f"Error recording with sounddevice: {e}")
        return None, None


def get_audio_input():
    """
    Get audio input from microphone using available backend.
    Tries PyAudio first, falls back to sounddevice, then to text input.
    
    Returns:
        tuple: (audio_data, recognizer) or (None, None) if fallback to text
    """
    recognizer = sr.Recognizer()
    
    # Try PyAudio first (original method)
    try:
        print("Attempting to use PyAudio microphone...")
        with sr.Microphone() as source:
            print('Listening....')
            recognizer.pause_threshold = 1
            audio = recognizer.listen(source, timeout=10)
            return audio, recognizer
    except (AttributeError, OSError) as e:
        print(f"PyAudio not available: {type(e).__name__}")
    
    # Try sounddevice backup
    try:
        print("Attempting to use sounddevice...")
        audio_data, samplerate = record_audio_with_sounddevice()
        
        if audio_data is not None:
            # Convert numpy array to WAV file
            with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as f:
                temp_file = f.name
            
            # Normalize audio data
            audio_normalized = np.int16(audio_data / np.max(np.abs(audio_data)) * 32767)
            wavfile.write(temp_file, samplerate, audio_normalized)
            
            # Read as speech_recognition audio
            with sr.AudioFile(temp_file) as source:
                audio = recognizer.record(source)
            
            # Clean up temp file
            os.remove(temp_file)
            return audio, recognizer
    except Exception as e:
        print(f"Sounddevice not available or failed: {type(e).__name__}: {e}")
    
    # If both fail, return None to trigger text fallback
    return None, recognizer


def recognize_audio(audio, recognizer):
    """
    Recognize speech from audio using Google Speech Recognition API.
    
    Args:
        audio: Audio data from sr.AudioData
        recognizer: sr.Recognizer instance
        
    Returns:
        str: Recognized text or 'None' if recognition failed
    """
    try:
        print('Recognizing...')
        query = recognizer.recognize_google(audio, language='en-US')
        return query
    except sr.UnknownValueError:
        return 'None'  # Could not understand audio
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
        return 'None'
    except Exception as e:
        print(f"Recognition error: {e}")
        return 'None'
