import speech_recognition as sr
import datetime
import webbrowser
import requests

import pyautogui
from gtts import gTTS

import pyttsx3

engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()





def take_command():
    """Listen for a command and convert it to text"""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source, phrase_time_limit=5)

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language="en-in")
        print(f"User said: {query}")
    except Exception:
        print("Say that again please...")
        return "None"
    return query.lower()


def open_youtube():
    speak("Opening YouTube")
    webbrowser.open("https://www.youtube.com")

def open_google():
    speak("Opening Google")
    webbrowser.open("https://www.google.com")

def open_whatsapp():
    speak("Opening WhatsApp Web")
    webbrowser.open("https://web.whatsapp.com")

def tell_time():
    str_time = datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The time is {str_time}")

def tell_date():
    today = datetime.date.today()
    speak(f"Today's date is {today.strftime('%B %d, %Y')}")

def play_music():
   
    youtube_song = "https://www.youtube.com/watch?v=mJPEf7vWb6Q&list=RDmJPEf7vWb6Q&start_radio=1"
    speak("Playing music for you 🎶")
    webbrowser.open(youtube_song)

def get_weather(city):
    api_key = "86307d8c6595fa12e8624c43443ff246"  
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": api_key, "units": "metric"}

    try:
        response = requests.get(base_url, params=params)
        data = response.json()

        if data["cod"] == 200:
            city_name = data["name"]
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            result = f"Weather in {city_name}: {temp}°C, {desc}"
            speak(result)
            print(result)
        else:
            speak("Sorry, I could not find that city.")
    except Exception as e:
        print("Error:", e)
        speak("Sorry, I could not fetch the weather right now.")

def get_news():
    api_key = "6e4ddb7c417717bfcdbe4beafa768cc5"  
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={api_key}"
    try:
        response = requests.get(url).json()
        articles = response["articles"][:5]
        speak("Here are the top 5 news headlines.")
        for i, article in enumerate(articles, 1):
            print(f"{i}. {article['title']}")
            speak(article["title"])
    except Exception as e:
        speak("Sorry, I couldn't fetch the news.")

def minimize_window():
    speak("Minimizing all windows")
    pyautogui.hotkey('win', 'd')

if __name__ == "__main__":
    speak("Hello Ameesha, I am your desktop assistant. How can I help you?")

    while True:
        query = take_command()

        if "youtube" in query:
            open_youtube()

        elif "google" in query:
            open_google()

        elif "whatsapp" in query:
            open_whatsapp()

        elif "time" in query:
            now = datetime.datetime.now().strftime("%I:%M %p")
            print("Assistant:", now)
            speak(f"The time is {now}")

        elif "date" in query:
            today = datetime.datetime.now().strftime("%B %d, %Y")
            print("Assistant:", today)
            speak(f"Today's date is {today}")

        elif "play music" in query:
            play_music()

        elif "news" in query:
            get_news()

        elif "minimize" in query:
            minimize_window()

        elif "weather" in query:
            speak("Please tell me the city name")
            city = take_command()
            if city != "None":
                get_weather(city)

        elif "hello" in query:
            speak("Hello Ameesha! How are you?")

        elif "exit" in query or "quit" in query or "stop" in query:
            speak("Goodbye Ameesha! Have a nice day.")
            break
