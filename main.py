import speech_recognition as sr
import pyttsx3
import openai
import os
import subprocess
import webbrowser
from datetime import datetime
from dotenv import load_dotenv

# Load API Key
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")
openai.api_base = "https://openrouter.ai/api/v1"


import pyttsx3

# Text to Speech Setup

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Use Hazel, or switch to 0 for David, 2 for Zira
engine.setProperty('rate', 180)  # Adjust speed (default ~200)
engine.setProperty('volume', 1.0)  # Max volume


def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()





# Listen to user
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Speech service is down.")
        return ""

# Ask OpenAI
def ask_openai(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="openai/gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful virtual assistant named Jarvis."},
                {"role": "user", "content": prompt}
            ]
        )
        answer = response['choices'][0]['message']['content']
        return answer
    except Exception as e:
        return f"Error: {str(e)}"


# Open applications
def open_app(app_name):
    app_name = app_name.lower()

    if "notepad" in app_name:
        subprocess.Popen(["notepad.exe"])
        speak("Opening Notepad.")
    elif "chrome" in app_name:
        subprocess.Popen(["C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"])
        speak("Opening Google Chrome.")
    elif "whatsapp" in app_name:
        whatsapp_path = "C:\\Users\\hp\\AppData\\Local\\WhatsApp\\WhatsApp.exe"
        if os.path.exists(whatsapp_path):
            os.startfile(whatsapp_path)
            speak("Opening WhatsApp.")
        else:
            speak("WhatsApp is not installed.")
    elif "word" in app_name:
        word_path = "C:\\Program Files\\Microsoft Office\\root\\Office16\\WINWORD.EXE"
        if os.path.exists(word_path):
            os.startfile(word_path)
            speak("Opening Microsoft Word.")
        else:
            speak("Microsoft Word is not found.")
    elif "downloads" in app_name:
        downloads_path = os.path.expanduser("~\\Downloads")
        os.startfile(downloads_path)
        speak("Opening Downloads folder.")
    else:
        speak("I couldn't find that app.")

# Play music
def play_music():
    music_folder = "C:\\Users\\hp\\Music"
    if os.path.exists(music_folder) and os.listdir(music_folder):
        song = os.listdir(music_folder)[0]
        os.startfile(os.path.join(music_folder, song))
        speak("Playing music.")
    else:
        speak("No music found.")

# YouTube Search
def play_on_youtube(query):
    speak(f"Searching YouTube for {query}")
    webbrowser.open(f"https://www.youtube.com/results?search_query={query}")

# Google Search
def search_google(query):
    speak(f"Searching Google for {query}")
    webbrowser.open(f"https://www.google.com/search?q={query}")

# Time
def get_time():
    now = datetime.now().strftime("%I:%M %p")
    speak(f"The time is {now}")

# Date
def get_date():
    today = datetime.now().strftime("%A, %B %d, %Y")
    speak(f"Today is {today}")

# Text to Speech Setup
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Try voices[1] if silent
engine.setProperty('rate', 170)
engine.setProperty('volume', 1.0)

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()


# Main
def main():
    speak("Jarvis is online. Say 'Hey Jarvis' to activate me.")

    while True:
        text = listen().lower()
        print(f"You said (wake + command): {text}")

        if "hey jarvis" in text:
            command = text.replace("hey jarvis", "").strip()
            
            if not command:
                speak("Yes, I'm listening.")
                command = listen().lower()

            print(f"Command to execute: {command}")

            if "exit" in command or "stop" in command:
                speak("Goodbye!")
                break

            elif "open" in command:
                open_app(command)

            elif "play music" in command:
                play_music()

            elif "youtube" in command:
                query = command.replace("youtube", "").strip()
                play_on_youtube(query)

            elif "search" in command:
                query = command.replace("search", "").strip()
                search_google(query)

            elif "time" in command:
                get_time()

            elif "date" in command:
                get_date()

            else:
                speak("Let me think...")
                response = ask_openai(command)
                print("Response from OpenAI:", response)
                if response:
                    speak(response)
                else:
                    speak("Sorry, I couldn't understand.")


if __name__ == "__main__":
    main()
