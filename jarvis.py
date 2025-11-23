import speech_recognition as sr
import pyttsx3
import os
import datetime
import wikipedia

# --- Initialization ---

# 1. Initialize the Text-to-Speech Engine
# pyttsx3 is used to give the assistant a voice
engine = pyttsx3.init('sapi5')  # 'sapi5' is Microsoft's speech API, works well on Windows
voices = engine.getProperty('voices')
# Set the voice (index 0 is usually male, index 1 is usually female, depending on your system)
engine.setProperty('voice', voices[0].id)


def speak(audio):
    """Function for the assistant to speak a given string."""
    engine.say(audio)
    engine.runAndWait()


def wishMe():
    """Wishes the user based on the time of day."""
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Good Morning!")
    elif hour >= 12 and hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")

    speak("I am Jarvis, your personal assistant. How may I help you?")


def takeCommand():
    """
    It takes microphone input from the user and returns a string output.
    """
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1  # Seconds of non-speaking data before a phrase is considered complete
        audio = r.listen(source)

    try:
        print("Recognizing...")
        # Use Google's speech recognition service
        query = r.recognize_bing(audio, language='en-in')
        print(f"User said: {query}\n")

    except Exception as e:
        # print(e) # Optional: uncomment to see the exact error
        print("Say that again please...")
        return "None"
    return query


def jarvis_core():
    """The main execution function of the assistant."""
    wishMe()
    while True:
        # The query is the transcribed user command
        query = takeCommand().lower()

        # --- Task Execution Based on Commands ---

        # 1. Wikipedia Search
        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            try:
                # Use the wikipedia library to fetch a summary
                results = wikipedia.summary(query, sentences=2)
                speak("According to Wikipedia")
                print(results)
                speak(results)
            except wikipedia.exceptions.PageError:
                speak(f"Sorry, I could not find anything about {query} on Wikipedia.")

        # 2. Open Application (e.g., Notepad)
        elif 'open notepad' in query:
            # Note: The exact path might need adjustment based on the OS and program name
            npath = "C:\\Windows\\system32\\notepad.exe"
            # Use os.startfile for Windows (os.system for other platforms)
            os.startfile(npath)
            speak("Opening Notepad for you.")

        # 3. Time Inquiry
        elif 'the time' in query:
            strtime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strtime}")

        # 4. Simple Conversation
        elif 'how are you' in query:
            speak("I am functioning optimally, thank you for asking.")

        # 5. Exit Command
        elif 'exit' in query or 'stop' in query:
            speak("Goodbye! Have a nice day.")
            break

        # 6. Default/Unknown Command
        elif query != "none":
            speak(f"I did not recognize the command '{query}'. Please try again.")


# --- Run the Assistant ---
if __name__ == "__main__":
    jarvis_core()