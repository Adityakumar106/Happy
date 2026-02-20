import speech_recognition as sr
import webbrowser
import pyttsx3

# Initialize recognizer and text-to-speech engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()

# Song Dictionary
songs = {
    "tum hi ho": "https://music.youtube.com/watch?v=K-3Yx_bBdG4",
    "channa mereya": "https://music.youtube.com/watch?v=284Ov7ysmf4",
    "kesariya": "https://music.youtube.com/watch?v=BddP6PYo2gs",
    "raabta": "https://music.youtube.com/watch?v=XRJ6iDHG23A",
    "agar tum saath ho": "https://music.youtube.com/watch?v=sK7riqg2mr4",
    "brown rang": "https://music.youtube.com/watch?v=JZ2k8EB3fN4",
    "desi kalakaar": "https://music.youtube.com/watch?v=VKrmGy4IQ2o",
    "love dose": "https://music.youtube.com/watch?v=5Eqb_-j3FDA",
    "high heels": "https://music.youtube.com/watch?v=0G8nm9eZ0pA",
    "dheere dheere": "https://www.youtube.com/watch?v=nCD2hj6zJEc"
}

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    c = c.lower()
    if c == "open google":
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif c == "open youtube":
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif c == "open facebook":
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")
    elif c == "open twitter":
        speak("Opening Twitter")
        webbrowser.open("https://www.twitter.com")
    elif c == "open youtube music":
        speak("Opening YouTube Music")
        webbrowser.open("https://music.youtube.com")
    elif c == "open gmail":
        speak("Opening Gmail")
        webbrowser.open("https://mail.google.com")
    elif c == "open news":
        speak("Opening Google News")
        webbrowser.open("https://news.google.com")
    elif c.startswith("play"):
        song_name = c.replace("play", "").strip()
        if song_name in songs:
            speak(f"Playing {song_name}")
            webbrowser.open(songs[song_name])
        else:
            speak("Sorry, I couldn't find that song.")
    elif c == "exit":
        speak("Goodbye!")
        exit()
    else:
        speak("Sorry, I don't understand that command.")

if __name__ == "__main__":
    speak("Initializing Happy Assistant...")

    while True:
        try:
            with sr.Microphone() as source:
                print("\nSay 'Happy' to activate...")
                recognizer.adjust_for_ambient_noise(source, duration=0.2)
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=2)
                wake_word = recognizer.recognize_google(audio)
                print("Heard:", wake_word)

            if wake_word.lower() == "happy":
                speak("Yes, I am listening.")
                with sr.Microphone() as source:
                    recognizer.adjust_for_ambient_noise(source, duration=0.2)
                    print("Listening for your command...")
                    audio = recognizer.listen(source, timeout=4, phrase_time_limit=5)
                    command = recognizer.recognize_google(audio)
                    print("Command recognized:", command)
                    processCommand(command)

        except sr.WaitTimeoutError:
            print("⏱️ No speech detected.")
        except sr.UnknownValueError:
            print("❌ Could not understand the audio.")
        except sr.RequestError as e:
            print(f"⚠️ Speech Recognition error: {e}")
        except Exception as e:
            print(f"Unexpected Error: {e}")