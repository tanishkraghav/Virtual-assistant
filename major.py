import speech_recognition as sr
import pyttsx3
import openai
import os
import datetime
import webbrowser
import subprocess
from dotenv import load_dotenv

# === Load API Key ===
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")
openai.api_base = "https://openrouter.ai/api/v1"  # For OpenRouter users

# === Initialize Text-to-Speech ===
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Try voices[0], [1], or [2]
engine.setProperty('rate', 180)
engine.setProperty('volume', 1.0)

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

# === Listen from Microphone ===
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = recognizer.listen(source, phrase_time_limit=6)
    try:
        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Speech recognition service is down.")
        return ""

# === Ask OpenAI GPT ===
def ask_openai(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="openai/gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful virtual assistant named Jarvis."},
                {"role": "user", "content": prompt}
            ]
        )
        return response['choices'][0]['message']['content']
    except Exception as e:
        return f"Error: {str(e)}"

# === Commands ===
def open_app(command):
    if "chrome" in command:
        speak("Opening Chrome")
        subprocess.Popen("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
    elif "word" in command:
        speak("Opening Microsoft Word")
        subprocess.Popen("C:\\Program Files\\Microsoft Office\\root\\Office16\\WINWORD.EXE")
    elif "whatsapp" in command:
        speak("Opening WhatsApp")
        subprocess.Popen("C:\\Users\\%USERNAME%\\AppData\\Local\\WhatsApp\\WhatsApp.exe")
    elif "downloads" in command:
        speak("Opening Downloads folder")
        subprocess.Popen(f'explorer "{os.path.expanduser("~")}\\Downloads"')
    else:
        speak("Sorry, I can't open that.")

def play_music():
    music_dir = os.path.expanduser("~/Music")
    songs = os.listdir(music_dir)
    if songs:
        speak("Playing music")
        os.startfile(os.path.join(music_dir, songs[0]))
    else:
        speak("No music found")

def get_time():
    time_str = datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The time is {time_str}")

def get_date():
    date_str = datetime.datetime.now().strftime("%A, %B %d, %Y")
    speak(f"Today is {date_str}")

def search_google(query):
    speak(f"Searching Google for {query}")
    webbrowser.open(f"https://www.google.com/search?q={query}")

def play_on_youtube(query):
    speak(f"Playing {query} on YouTube")
    webbrowser.open(f"https://www.youtube.com/results?search_query={query}")

# === Main Function ===
def main():
    speak("Jarvis is online. Say 'Hey Jarvis' to activate me.")
    while True:
        text = listen().lower()

        if "hey jarvis" in text:
            command = text.replace("hey jarvis", "").strip()

            if not command:
                speak("Yes, I'm listening.")
                command = listen().lower()

            if "exit" in command or "stop" in command:
                speak("Goodbye!")
                break

            elif "open" in command:
                open_app(command)

            elif "play music" in command:
                play_music()

            elif "youtube" in command:
                play_on_youtube(command.replace("youtube", "").strip())

            elif "search" in command:
                search_google(command.replace("search", "").strip())

            elif "time" in command:
                get_time()

            elif "date" in command:
                get_date()

            else:
                speak("Let me think...")
                response = ask_openai(command)
                if response:
                    speak(response)
                else:
                    speak("Sorry, I didn't get a response.")

if __name__ == "__main__":
    main()
