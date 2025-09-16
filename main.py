import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import time

# pip install pocketsphinx

engine = pyttsx3.init('sapi5')
engine.setProperty('rate',180)
engine.setProperty('volume',1)

recognizer = sr.Recognizer()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)

    
if __name__ == "__main__":
    speak("Initializing Jarvis....")
    while True:
        # Listen for the wake word jarvis
        # obtain audio from the microphone
        r = sr.Recognizer()

        print("recognizing....")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=5, phrase_time_limit=1)
            word = r.recognize_google(audio)           
            if "jarvis" in word.lower():
                print("Wake word detected")
                speak("Ya")
                
                # Listen for command
                with sr.Microphone() as source:
                    print("Jarvis active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    print("Command:" , command)

                    processCommand(command)


        except Exception as e:
            print("Error: ".format(e))
 


