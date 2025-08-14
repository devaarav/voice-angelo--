import speech_recognition as sr
import pyttsx3
import pyaudio  # Required for microphone input
from datetime import datetime

engine = pyttsx3.init()

#def speak(text):
    #engine.say(text)
    #engine.runAndWait()

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate',150)
    engine.say(text)
    engine.runAndWait()

def get_audio():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)
        try:
            command = r.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            print("Sorry, I didn't understand that.")
            return ""
        except sr.RequestError as e:
            print(f"Error with the request: {e}")
            return ""

def respond_to_command(command):
    if "hello" in command:
        speak("Hello there, how may I help you kind sir or my lady?")
    elif "your name" in command:
        speak("My name is your assistant.")
    elif "time" in command:
        now = datetime.now()
        speak(f"The current time is {now.strftime('%H:%M')}")
    elif "date" in command:
        now = datetime.now()
        speak(f"Today is {now.strftime('%Y-%m-%d')}")
    elif "exit" in command or "stop" in command:
        speak("Goodbye my kind sir or my lady.")
        exit()
    else:
        speak("Sorry, I didn't understand that.")

def main():
    speak("Hello, I am your assistant. How can I help you?")
    while True:
        command = get_audio()
        if command:
            respond_to_command(command)

if __name__ == "__main__":
    main()
