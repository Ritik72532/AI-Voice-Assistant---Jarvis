import speech_recognition as sr
import pyttsx3   # text to speech 
import webbrowser
import musicLibrary 
import requests
import os
from dotenv import load_dotenv
import time 
# Load .env file
load_dotenv()

# Get API key from environment
api_key = os.getenv("NEWS_API_KEY")
# ai 
from transformers import pipeline
print("Loading AI model...")
chatbot = pipeline("text-generation", model="gpt2")  
print("AI model loaded")

engine = pyttsx3.init()
# function for ai 
# max_new_tokens for answer's length , temperature for creative answers and do_sample for randomness
def ask_ai(prompt):
    response = chatbot(prompt, max_new_tokens=60,
               temperature=0.7,
               do_sample=True)
    return response[0]["generated_text"]
def speak(text):
    engine = pyttsx3.init('sapi5')   # Recreate engine each time
    engine.setProperty('rate', 170)
    engine.setProperty('volume', 1.0)
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def processCommand(c):
     if "open youtube" in c.lower():
          webbrowser.open("https://youtube.com")
     elif "open google" in c.lower():
          webbrowser.open("https://google.com")    
     elif c.lower().startswith("play"):
          song = c.lower().split(" ")[1] 
          link = musicLibrary.music[song] 
          webbrowser.open(link)
     elif "news" in c.lower():
         # Build URL
            print("hello world ")
            url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={api_key}"

            response = requests.get(url)
            data = response.json()

            titles = [article["title"] for article in data["articles"]]
            speak("Here are the top headlines")

            for title in titles[:5]:   # Speak only first 5
             speak(title)
     elif "tell me" in c.lower():
          question = c.lower().replace("tell me", "").strip()
    
          speak("Let me think")
    
          answer = ask_ai(question)
    
          speak(answer)

if __name__ == "__main__":

    speak("Initializing Jarvis...")

    r = sr.Recognizer()

    while True:

        print("recognizing...")

        try:
            # -------- FIRST LISTEN --------
            with sr.Microphone() as source:
                print("Listening...")
                r.adjust_for_ambient_noise(source, duration=0.5)
                audio = r.listen(source, timeout=4, phrase_time_limit=3)

            word = r.recognize_google(audio)
            print("You said:", word)

            # -------- WAKE WORD --------
            if "jarvis" in word.lower():
                print("Wake word detected")

                # 🔥 Ensure mic fully released
                time.sleep(0.5)

                speak("Yes sir")

                # 🔥 Give speaker time to finish
                time.sleep(1)

                # -------- SECOND LISTEN --------
                with sr.Microphone() as source:
                    print("Jarvis active")
                    r.adjust_for_ambient_noise(source, duration=0.5)
                    audio = r.listen(source, timeout=3, phrase_time_limit=3)

                command = r.recognize_google(audio)
                print("Command:", command)

                processCommand(command)

        except Exception as e:
            print("Error:", e)