import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import pywhatkit
import random
import webbrowser as web




engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
# print(voices[0].id)
engine.setProperty('voice', voices[0].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()


def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour>= 0 and hour <12:
        speak("good morning!")
    elif hour>=12 and hour <18:
        speak("good afternoon!")
    else:
        speak("good evening!")
    speak("I am Alex, please tell me how can I help you!")

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source,timeout=1,phrase_time_limit=5)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(f"User said: {query}\n")

    except Exception as e:
        # print(e)
        print("Say that again please...")
        return "none"
    return query





if __name__ == "__main__":
    wishMe()
    #while True:
    if 1:
        query = takeCommand().lower()
        if 'wikipedia' in query:
            speak("Searching Wikipedia...")
            query = query.replace("wikipedia", "")
            result = wikipedia.summary(query, sentences=2)
            speak("According to wikipedia")
            speak(result)
            # print(result)

        elif 'youtube' in query:
            webbrowser.open("youtube.com")

        elif 'google' in query:
            speak("Mam, what should I search on google ")
            cm = takeCommand().lower()
            webbrowser.open(f"{cm}")



        elif 'play my music' in query:
            music_dir = 'D:\\Music\\hindi'
            songs = os.listdir(music_dir)
            rd = random.choice(songs)
            print(rd)
            os.startfile(os.path.join(music_dir, rd))

        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Mam, the time is {strTime}")
            print(strTime)

        if 'day' in query:
                day = datetime.datetime.today().weekday() + 1
                Day_dict = {1: 'Monday', 2: 'Tuesday', 3: 'Wednesday', 4: 'Thursday', 5: 'Friday', 6: 'Saturday', 7: 'Sunday'}
                day_of_the_week = Day_dict[day]
                speak("The day is " + day_of_the_week)
        from datetime import date
        if 'date' in query:
            Month_dict = {1: 'January', 2: 'February', 3: 'March', 4: 'April', 5: 'May', 6: 'June', 7: 'July', 8: 'August', 9: 'September', 10: 'October', 11: 'November', 12: 'December'}
            fdate = date.today().strftime('%d %m %Y')
            speak("Month is "+ fdate)




        elif 'open code' in query:
            codePath = "C:\\Users\\Kittu\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codePath)

        elif 'open photoshop' in query:
            photoshop = "C:\\Program Files\\Adobe\\Adobe Photoshop 2020\\Photoshop.exe"
            os.startfile(photoshop)

        elif 'play' in query:
            song = query.replace('play', '')
            speak('playing' + song)
            pywhatkit.playonyt(song)

        elif 'message to me' in query:
            speak("I am your assistant mam and I am glad to be with you and work for you")
            speak("I will serve my best mam")

        elif 'really' in query:
            speak("Yes")








































