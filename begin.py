import datetime
import pywhatkit
import pyjokes
import speech_recognition as sr
import wikipedia
import pyaudio
import pyttsx3

def talk(text):
    """Make Alexa speak with the given text."""
    engine = pyttsx3.init() # Reinitialize engine every initilization to avoid memory leak
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    engine.say(text)
    engine.runAndWait()
    engine.stop() # Properly stop the engine after speaking to release resources

def take_command():
    listener = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print('Listning...')
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()
            if 'alexa' in command:
                command = command.replace('alexa', '').strip()
                print(f'Command: {command}')
                return command
    except Exception:
        pass
    return ''

def run_alexa():

    """"process the user's command and respond accordingly."""

    command = take_command()

    if not command: 
        return

    if 'play' in command:
        song = command.replace('play', '').strip()
        talk(f'Playing {song}')
        pywhatkit.playonyt(song)
    
    elif 'time' in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        print(f'Current time is {time}')
        talk(f'Current time is {time}')

    elif 'who is' in command:
        person = command.replace('who is', '').strip()
        info = wikipedia.summary(person, 1)
        print(info)
        talk(info)

    elif 'joke' in command:
        joke = pyjokes.get_joke()
        print(joke)
        talk(joke)

    elif 'stop' in command:
        talk('Goodbye!')
        exit()

    elif 'date' in command:
        talk('Sorry, I have a headache.')

if __name__ == "__main__":
    talk("Hello, I am Alexa. Say Alexa followed by a command like time, play a song, who is someone, or joke.")
    while True:
        run_alexa()
