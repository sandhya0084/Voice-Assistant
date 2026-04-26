import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.pause_threshold = 0.8 
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        return ""

def main():
    speak("Voice assistant online.")

    while True:
        command = listen()
        if not command: continue

        # 1. GREETINGS & TIME
        if any(word in command for word in ["hello", "hi"]):
            speak("Hi! How can I help you?")

        elif "time" in command:
            now = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {now}")

        # 2. VOICE TO TEXT GENERATION (DICTATION)
        elif any(word in command for word in ["write", "take a note", "dictate", "type"]):
            speak("What should I write down?")
            text_to_save = listen()
            if text_to_save:
                # Generates a text file with the transcribed voice
                filename = f"note_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                with open(filename, "w") as f:
                    f.write(text_to_save)
                speak(f"I have converted your voice to text and saved it as {filename}")
            else:
                speak("I didn't hear anything to write down.")

        # 3. OPENING APPS & WEBSITES
        elif "open" in command:
            if "calculator" in command:
                speak("Opening Calculator")
                os.system("calc")
            elif "gmail" in command:
                speak("Opening Gmail")
                webbrowser.open("https://mail.google.com")
            elif "youtube" in command:
                speak("Opening YouTube")
                webbrowser.open("https://youtube.com")
            elif "github" in command:
                speak("Opening GitHub")
                webbrowser.open("https://github.com")
            elif "claude" in command:
                speak("Opening Claude AI")
                webbrowser.open("https://claude.ai")
            else:
                domain = command.replace("open", "").strip()
                speak(f"Searching for {domain} online")
                webbrowser.open(f"https://www.{domain}.com")

        # 4. SEARCH LOGIC
        elif "search" in command:
            query = command.replace("search for", "").replace("search", "").strip()
            if not query:
                speak("What should I search for?")
                query = listen()
            
            if query:
                webbrowser.open(f"https://www.google.com/search?q={query}")
                speak(f"Searching Google for {query}")

        # 5. EXIT
        elif any(word in command for word in ["stop", "exit", "bye"]):
            speak("Goodbye! Have a great day.")
            break

        else:
            speak("I'm not sure how to do that yet.")

if __name__ == "__main__":
    main()


