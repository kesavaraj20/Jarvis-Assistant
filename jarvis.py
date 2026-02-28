import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import smtplib
import pyautogui
import pygame

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

pygame.mixer.init()

music_dir = r'D:\music'
songs = [f for f in os.listdir(music_dir) if f.endswith(('.mp3', '.wav'))]
current_song_index = 0

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Good Morning!")
    elif hour >= 12 and hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("I am Jarvis Sir. Please tell me how may I help you")

def greet_conversation():
    speak("Hi, I am Jarvis. How are you today?")
    user_response = takeCommand()
    if "good" in user_response or "fine" in user_response:
        speak("Great! How can I assist you today?")
    else:
        speak("No worries. I am here to help you anyway.")

def takeCommand():
    r = sr.Recognizer()
    r.energy_threshold = 3000
    r.dynamic_energy_threshold = True
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
    except:
        return "None"
    return query.lower()

def sendEmail(to, content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login('yourEmail@gmail.com', 'yourAppPassword')
    server.sendmail('yourEmail@gmail.com', to, content)
    server.quit()

def play_song(index):
    global songs, current_song_index
    if songs:
        song_path = os.path.join(music_dir, songs[index])
        pygame.mixer.music.load(song_path)
        pygame.mixer.music.play()
        speak(f"Playing {songs[index]}")
    else:
        speak("No songs found!")

def stop_music():
    pygame.mixer.music.stop()
    speak("Music stopped")

def next_song():
    global current_song_index
    if songs:
        current_song_index = (current_song_index + 1) % len(songs)
        play_song(current_song_index)

def prev_song():
    global current_song_index
    if songs:
        current_song_index = (current_song_index - 1) % len(songs)
        play_song(current_song_index)

def volume_up():
    pygame.mixer.music.set_volume(min(pygame.mixer.music.get_volume() + 0.1,1.0))
    speak("Volume increased")

def volume_down():
    pygame.mixer.music.set_volume(max(pygame.mixer.music.get_volume() - 0.1,0.0))
    speak("Volume decreased")

if __name__ == "__main__":
    wishMe()
    greet_conversation()

    while True:
        query = takeCommand()

        if 'hi jarvis' in query:
            speak("Hi Sir! I am ready to help you.")
        elif 'how are you' in query:
            speak("I am fine, Sir. How can I assist you today?")
        elif 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            speak(results)
        elif 'youtube' in query:
            webbrowser.open("youtube.com")
        elif 'google' in query:
            webbrowser.open("google.com")
        elif 'stackoverflow' in query:
            webbrowser.open("stackoverflow.com")
        elif 'play music' in query:
            play_song(current_song_index)
        elif 'stop music' in query:
            stop_music()
        elif 'next song' in query:
            next_song()
        elif 'previous song' in query:
            prev_song()
        elif 'volume up' in query:
            volume_up()
        elif 'volume down' in query:
            volume_down()
        elif 'time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strTime}")
        elif 'open code' in query:
            codePath = r"C:\Users\Kesavaraj.G\AppData\Local\Programs\Microsoft VS Code\Code.exe"
            if os.path.exists(codePath):
                os.startfile(codePath)
            else:
                speak("VS Code path not found!")
        elif 'open my folder' in query:
            folder_path = r"D:\project\jarvis"
            if os.path.exists(folder_path):
                os.startfile(folder_path)
            else:
                speak("Project folder not found!")
        elif 'email to' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                to = "friendEmail@gmail.com"
                sendEmail(to, content)
                speak("Email has been sent!")
            except:
                speak("Sorry, I am not able to send this email")
        elif 'right click' in query:
            pyautogui.click(button='right')
            speak("Right click done")
        elif 'scroll up' in query:
            pyautogui.press('up')
            speak("Scrolled up")
        elif 'scroll down' in query:
            pyautogui.press('down')
            speak("Scrolled down")
