import pyttsx3


# Create the speech engine
engine = pyttsx3.init()


# Configure voice
engine.setProperty("rate", 175)
engine.setProperty("volume", 1.0)


def speak(text):
    """
    Convert text into speech using Windows' local
    text-to-speech system.
    """

    print(f"JARVIS: {text}")

    try:
        engine.say(text)
        engine.runAndWait()

    except Exception as e:
        print(f"TTS ERROR: {e}")