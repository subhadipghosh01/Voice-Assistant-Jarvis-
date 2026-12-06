import speech_recognition as sr
import pyttsx3
import webbrowser
import sys
import pyaudiowpatch as pyaudio
sys.modules["pyaudio"]=pyaudio
import musiclibrary
import requests

def weather():
    while True:
        print("For which city ")
        speak("For which city ")



        r=sr.Recognizer()
        with sr.Microphone() as source:
            audio=r.listen(source)


        try:

            city=r.recognize_google(audio)


            api_key="8d6833f1d35b4b8c88b135219261311"
            
            url=f"https://api.weatherapi.com/v1/current.json?key={api_key}&q={city},India"
            
            
            response=requests.get(url)
            data=response.json()
            humidity=data["current"]["humidity"]
            temp=data["current"]["temp_c"]
            rain=data["current"]["chance_of_rain"]
            wind=data["current"]["wind_kph"]


            print(f"Weather Reaport in {city} :")
            speak(f"Weather Reaport in {city}")
            print(f"Humidity : {humidity} %")
            speak(f"Humidity : {humidity} percent")
            print(f"Temperature : {temp} °C")
            speak(f"Temperature : {temp} degree celcius")
            print(f"Rain : {rain} %")
            speak(f"Rain : {rain} percent")
            print(f"Wind : {wind} km/h")
            speak(f"Wind : {wind} kilometer per hour")

            break

        except:
            print("Something went wrong , please try again")
            print("Something went wrong , please try again")




def speak(text):
    engine=pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()


def processcommand(c):
    if "open google" in c.lower():
        print("Opening Google")
        speak("Opening Google")
        webbrowser.open("https://google.com")
    elif "open youtube" in c.lower():
        print("Opening YouTube")
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")
    elif "open facebook" in c.lower():
        print("Opening Facebook")
        speak("Opening Facebook")
        webbrowser.open("https://facebook.com")
    elif "open instagram" in c.lower():
        print("Opening Instagram")
        speak("Opening Instagram")
        webbrowser.open("https://instagram.com")
    elif c.lower().startswith("play"):
        song=c.lower().split(" ")[1]
        print(f"Playing {song}")
        if song=="born":
            speak(f"Playing Born to Shine")
        else:
            speak(f"Playing {song}")
        link=musiclibrary.music[song]
        webbrowser.open(link)
    elif "weather" in c.lower():
        weather()
         




if __name__=="__main__":
    speak("Initializing AI Assistant")
    print("Initializing AI Assistant")

    y=True
    while y:
        try:
            r=sr.Recognizer()
            with sr.Microphone() as source:
                print("Recognizing...")
                audio=r.listen(source,timeout=4,phrase_time_limit=1)
            word=r.recognize_google(audio)
            print(f"YOU: {word}")
            if "hello" in word.lower():
                print("Hello Sir , I am present at your service , How can I help you")
                speak("Hello Sir , I am present at your service , How can I help you")
                while True:
                    r=sr.Recognizer()
                    with sr.Microphone() as source:
                        print("Listening for command...")
                        audio=r.listen(source)
                    command=r.recognize_google(audio)
                    print(f"YOU: {command}")
                    if "exit" in command.lower():
                        print(f"Exiting AI")
                        speak(f"Exiting AI")
                        print(f"Thank you sir , Have a good day")
                        speak(f"Thank you sir , Have a good day")
                        y=False
                        break

                    processcommand(command)

            if "exit" in word.lower():
                                    print(f"Exiting AI")
                                    speak(f"Exiting AI")
                                    print(f"Thank you sir , Have a good day")
                                    speak(f"Thank you sir , Have a good day")
                                    break

        except Exception as e:
            print(e)