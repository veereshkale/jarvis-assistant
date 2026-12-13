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

Microphone access and operating-system commands require a local desktop environment.
