import pyttsx3
import speech_recognition as sr
from google import genai  # Correct 2026 Import
import os

# 1. Setup Gemini Client
# Make sure your API Key is set in your environment or paste it here
client = genai.Client(api_key="YOUR_API_KEY")

# 2. Setup Voice (Fix for SAPI5 KeyError)
try:
    engine = pyttsx3.init('sapi5')
except:
    engine = pyttsx3.init()

def speak(text):
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    try:
        # This is where the OSError happens if no mic is found
        with sr.Microphone() as source:
            print("Listening...")
            r.pause_threshold = 1
            audio = r.listen(source)
            print("Recognizing...")
            return r.recognize_google(audio)
    except OSError:
        return "MIC_ERROR"
    except Exception:
        return ""

# --- Execution ---
print("--- Jarvis Lite Online ---")
user_input = listen()

if user_input == "MIC_ERROR":
    print("❌ ERROR: No microphone found. Check your Windows Sound Settings.")
    speak("I cannot hear you. Please connect a microphone.")
elif user_input:
    # Use the 2026 model 'gemini-3-flash'
    response = client.models.generate_content(
        model="gemini-3-flash",
        contents=user_input
    )
    speak(response.text)