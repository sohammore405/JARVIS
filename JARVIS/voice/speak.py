import pyttsx3


engine = pyttsx3.init()

current_language = "english"


# ============================================================
# LANGUAGE
# ============================================================

def set_language(language):

    global current_language

    language = language.lower().strip()

    if language in ["english", "hindi", "marathi"]:

        current_language = language

        print(
            f"Voice language changed to: {current_language}"
        )

        return True

    return False


def get_language():

    return current_language


# ============================================================
# FIND WINDOWS VOICE
# ============================================================

def find_voice(language):

    voices = engine.getProperty("voices")

    if language == "english":

        keywords = [
            "english",
            "en-in",
            "en-us",
            "en-gb"
        ]

    elif language == "hindi":

        keywords = [
            "hindi",
            "hi-in",
            "hi"
        ]

    elif language == "marathi":

        keywords = [
            "marathi",
            "mr-in",
            "mr"
        ]

    else:

        keywords = ["english"]


    for voice in voices:

        name = str(
            getattr(
                voice,
                "name",
                ""
            )
        ).lower()

        voice_id = str(
            getattr(
                voice,
                "id",
                ""
            )
        ).lower()

        language_text = name + " " + voice_id

        for keyword in keywords:

            if keyword in language_text:

                return voice.id


    # If requested language isn't installed,
    # return the default Windows voice.

    return None


# ============================================================
# SPEAK
# ============================================================

def speak(text):

    print(
        "JARVIS:",
        text
    )

    try:

        voice_id = find_voice(
            current_language
        )

        if voice_id:

            engine.setProperty(
                "voice",
                voice_id
            )

        engine.say(
            str(text)
        )

        engine.runAndWait()

    except Exception as error:

        print(
            "Voice error:",
            error
        )