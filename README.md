# Jarvis Voice Assistant

A local Python voice-assistant experiment supporting basic speech commands, browser actions, time announcements, text-to-speech, and Windows Notepad.

## Features
- Microphone speech recognition
- Text-to-speech output
- Open Google or YouTube
- Report the current time
- Open Notepad on Windows

## Technologies
Python, SpeechRecognition, pyttsx3, and PyAudio.

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python jarvis.py
```

Grant microphone access to the terminal or Python application in your operating system's privacy settings. The voice-recognition service needs an internet connection. Notepad support is Windows-only; Google and YouTube open in the default browser.

On Linux, install the system packages required by PyAudio (commonly `portaudio19-dev` and `python3-dev`) before installing requirements. On macOS, install PortAudio with the system package manager first.

## Screenshot

Not included: this application requires a live microphone and audio output, neither of which is available in this environment.
