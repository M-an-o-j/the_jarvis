import pyttsx3
import speech_recognition as sr
import wikipedia
import pywhatkit as kit
import datetime
import os

# Initialize text-to-speech engine
engine = pyttsx3.init()

# Set properties for the engine
engine.setProperty('rate', 150)  # Speed of speech
engine.setProperty('volume', 0.5)  # Volume (0.0 to 1.0)

# Function to speak text
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function for listening to voice commands
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)  # Adjust for ambient noise
        audio = recognizer.listen(source)
    
    try:
        command = recognizer.recognize_google(audio).lower()
        print(f"Command recognized: {command}")
        return command
    except sr.UnknownValueError:
        speak("Sorry, I could not understand that.")
        return ""
    except sr.RequestError:
        speak("Sorry, my speech service is down.")
        return ""

# Function to respond based on the command
def respond(command):
    if 'hello' in command:
        speak("Hello, how can I assist you today?")
    
    elif 'what is your name' in command:
        speak("I am Jarvis, your personal assistant.")
    
    elif 'time' in command:
        current_time = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {current_time}")
    
    elif 'date' in command:
        current_date = datetime.datetime.now().strftime("%B %d, %Y")
        speak(f"Today's date is {current_date}")
    
    elif 'search' in command:
        speak("What would you like to search for?")
        query = listen()
        if query:
            result = wikipedia.summary(query, sentences=2)
            speak(result)
    
    elif 'play' in command:
        speak("What song would you like to play?")
        song = listen()
        if song:
            kit.playonyt(song)
            speak(f"Playing {song} on YouTube.")
    
    elif 'open' in command:
        speak("Which application would you like me to open?")
        app = listen()
        if app:
            os.system(f"start {app}")
            speak(f"Opening {app}.")
    
    elif 'goodbye' in command or 'exit' in command:
        speak("Goodbye! Have a nice day!")
        exit()

# Main function to run the assistant
def main():
    speak("Jarvis is now online.")
    
    while True:
        command = listen()
        if command:
            respond(command)

if __name__ == "__main__":
    main()
