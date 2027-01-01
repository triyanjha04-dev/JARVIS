import pyttsx3


engine = pyttsx3.init()

engine.setProperty("rate", 175)
engine.setProperty("volume", 1.0)
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[1].id)



def speak(text):
     

    engine.say(text)
    engine.runAndWait()
    voices = engine.getProperty("voices")
    
   

    for i, voice in enumerate(voices):

        print("Index:", i)
        print("Name:", voice.name)
        print("ID:", voice.id)
        print()


if __name__ == "__main__":

    speak(
        "Good evening, sir. "
        "Voice synthesis is online. "
        "It appears you've finally given me a voice."
    )