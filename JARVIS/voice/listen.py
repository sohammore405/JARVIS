import speech_recognition as sr


recognizer = sr.Recognizer()

current_language = "english"


def set_listen_language(language):

    global current_language

    if language in ["english", "hindi", "marathi"]:
        current_language = language


def get_listen_language():

    return current_language


def listen():

    language_codes = {

        "english": "en-IN",

        "hindi": "hi-IN",

        "marathi": "mr-IN"
    }

    recognition_language = language_codes.get(
        current_language,
        "en-IN"
    )

    with sr.Microphone() as source:

        print()
        print("Listening...")

        recognizer.adjust_for_ambient_noise(
            source,
            duration=0.5
        )

        try:

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=10
            )

        except sr.WaitTimeoutError:

            print("No speech detected.")

            return ""

    try:

        print(
            "Recognizing...",
            f"({recognition_language})"
        )

        command = recognizer.recognize_google(
            audio,
            language=recognition_language
        )

        print("You:", command)

        return command.lower().strip()

    except sr.UnknownValueError:

        print(
            "Sorry, I could not understand."
        )

        return ""

    except sr.RequestError as error:

        print(
            "Speech recognition service error:"
        )

        print(error)

        return ""

    except ConnectionAbortedError:

        print(
            "Speech recognition connection "
            "was aborted."
        )

        return ""

    except Exception as error:

        print(
            "Speech recognition error:"
        )

        print(error)

        return ""