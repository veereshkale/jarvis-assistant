"""Basic desktop voice-assistant commands."""

import datetime
import os
import platform
import subprocess
import webbrowser

import pyttsx3
import speech_recognition as speech


engine = pyttsx3.init()
recognizer = speech.Recognizer()


def speak(message: str) -> None:
    print(message)
    engine.say(message)
    engine.runAndWait()


def listen() -> str | None:
    with speech.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("Listening...")
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio)
        print(f"You said: {command}")
        return command.lower()
    except speech.UnknownValueError:
        speak("Sorry, I could not understand that.")
    except speech.RequestError as error:
        speak(f"Speech recognition is unavailable: {error}")
    return None


def open_application(command: str) -> bool:
    system = platform.system()
    if "notepad" in command:
        if system == "Windows":
            subprocess.Popen(["notepad.exe"])
            speak("Opening Notepad.")
            return True
        speak("Notepad is only available on Windows.")
        return True
    return False


def handle_command(command: str) -> None:
    if open_application(command):
        return
    if "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google.")
    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube.")
    elif "time" in command:
        current = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {current}.")
    elif "exit" in command or "stop" in command:
        speak("Goodbye.")
        raise SystemExit(0)
    else:
        speak("That command is not supported.")


def main() -> int:
    speak("Voice assistant started.")
    while True:
        command = listen()
        if command:
            handle_command(command)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
