import pyttsx3
import speech_recognition as sr
import datetime
import pyaudio
import wikipedia
import webbrowser
import pyttsx3
import speech_recognition as sr
import datetime
import pyaudio
import wikipedia
import webbrowser
import os
import smtplib
import nltk
from bs4 import BeautifulSoup

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()
 
def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Hello, Good Morning")
    elif hour >= 12 and hour < 18:
        speak("Hello, Good Afternoon")
    else:
        speak("Good Evening")
    speak("I am Friday, Sir")

def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 2
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
    except Exception as e:
        speak("Sorry sir, I did not understand. Please try again")
        return "None"
    return query

reminders = []

def set_reminder(task, remind_time):
    reminders.append((task, remind_time))
    speak(f"Reminder set for {task} at {remind_time}")

def check_reminders():
    current_time = datetime.datetime.now().strftime("%H:%M")
    for task, r_time in reminders:
        if r_time == current_time:
            speak(f"Reminder: {task}")

def open_website(query):
    if 'youtube' in query:
        webbrowser.open("youtube.com")
    elif 'google' in query:
        webbrowser.open("google.com")
    elif 'whatsapp' in query:
        webbrowser.open("https://web.whatsapp.com")
    elif 'amazon' in query:
        webbrowser.open("https://www.amazon.in/")
    elif 'google map' in query:
        webbrowser.open("https://www.google.com/maps")
    elif 'gmail' in query:
        webbrowser.open("https://mail.google.com")
        speak("Opening Gmail")
    elif 'flipkart' in query:
        webbrowser.open("https://mail.flipkart.com")
        speak("opening flipkart")
    elif 'spotify' in query:
        webbrowser.open("https://open.spotify.com")
        speak("opening spotify")
    elif 'tata motors' in query:
        webbrowser.open("https://cars.tatamotors.com")
        speak("opening tata motors")
    elif 'maruti suzuki' in query:
        webbrowser.open("https://www.marutisuzuki.com")
        speak("opening maruti suzuki")
    elif 'mahindra' in query:
        webbrowser.open("http://auto.mahindra.com/suv")
        speak("opening Mahindra auto")
    elif'car' in query:
        webbrowser.open("https://www.car.com/")
        speak("opening car website")

def open_app(query):
    if 'code' in query:
        codePath = "C:\\Users\\amite\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
        os.startfile(codePath)
    elif 'steam' in query:
        steamPath = "C:\\Program Files (x86)\\Steam\\Steam.exe"
        os.startfile(steamPath)
    elif 'chrome' in query:
        chromePath = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
        os.startfile(chromePath)

if __name__ == "__main__":
    wishMe()
    while True:
        query = takecommand().lower()

        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=3)
            speak("According to Wikipedia")
            print(results)
            speak(results)

        elif 'open' in query:
            open_website(query)

        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strTime}")


def open_website(query):
    websites = {
        'youtube': 'youtube.com',
        'google': 'google.com',
        'whatsapp': 'https://web.whatsapp.com',
        'amazon': 'https://www.amazon.in/',
        'google map': 'https://www.google.com/maps',
        'gmail': 'https://mail.google.com',
        'flipkart': 'https://mail.flipkart.com',
        'spotify': 'https://open.spotify.com',
        'tata motors': 'https://cars.tatamotors.com',
        'maruti suzuki': 'https://www.marutisuzuki.com',
        'mahindra': 'http://auto.mahindra.com/suv'
        
    }
    if query in websites:
        webbrowser.open(websites[query])
        if query == 'gmail':
            speak("Opening Gmail")
        elif query == 'flipkart':
            speak("opening flipkart")
        elif query == 'spotify':
            speak("opening spotify")
        elif query == 'tata motors':
            speak("opening tata motors")
        elif query == 'maruti suzuki':
            speak("opening maruti suzuki")
        elif query == 'mahindra':
            speak("opening Mahindra auto")
        elif query == 'amazon':
            speak("opening amazon") 


def open_app(query):
    apps = {
        'code': 'C:\\Users\\amite\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe',
        'steam': 'C:\\Program Files (x86)\\Steam\\Steam.exe',
        'chrome': 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'
    }
     