# ============================================================
#                    J.A.R.V.I.S.
#             PERSONAL AI ASSISTANT
# ============================================================

# =========================
# VOICE INPUT
# =========================

from voice.listen import (
    listen,
    set_listen_language
)

# =========================
# VOICE OUTPUT
# =========================

from voice.speak import (
    speak,
    set_language,
    get_language
)

# =========================
# OLLAMA AI BRAIN
# =========================

from brain.ollama_brain import ask_ollama

# =========================
# COMMAND INTERPRETER
# =========================

from commands.command_interpreter import (
    interpret_command
)

# =========================
# APPLICATIONS
# =========================

from commands.applications import (
    open_calculator,
    open_notepad,
    open_chrome
)

# =========================
# TIME / DATE
# =========================

from commands.system import (
    get_time,
    get_date
)

# =========================
# SYSTEM INFORMATION
# =========================

from commands.system_info import (
    get_battery,
    get_cpu,
    get_ram,
    get_disk
)

# =========================
# NETWORK
# =========================

from commands.network_info import (
    get_hostname,
    get_ip,
    check_internet
)

# =========================
# BROWSER
# =========================

from commands.browser import (
    search_web
)

# =========================
# SYSTEM CONTROL
# =========================

from commands.system_control import (
    open_downloads,
    open_documents,
    open_desktop,
    lock_computer
)

# =========================
# SCREENSHOT
# =========================

from commands.screen_control import (
    take_screenshot
)

# =========================
# FOLDER CONTROL
# =========================

from commands.file_control import (
    open_folder
)

# =========================
# MEMORY
# =========================

from memory.voice_memory import (
    remember_command,
    recall_command
)

# =========================
# REMINDERS
# =========================

from reminders.reminder import (
    add_reminder,
    start_reminder_checker
)


# ============================================================
#                    START JARVIS
# ============================================================

print()
print("==============================================")
print("          J.A.R.V.I.S. PERSONAL AI")
print("==============================================")
print()

print("Languages available:")
print("1. English")
print("2. Hindi")
print("3. Marathi")
print()

# Default language
set_language("english")
set_listen_language("english")

speak(
    "JARVIS is online. How can I help you?"
)

# Start reminder system
start_reminder_checker()


# ============================================================
#                    MAIN LOOP
# ============================================================

while True:

    # --------------------------------------------------------
    # LISTEN
    # --------------------------------------------------------

    command = listen()

    if not command:
        continue

    command = command.lower().strip()

    print()
    print("You:", command)


    # ========================================================
    # LANGUAGE SWITCHING
    # ========================================================

    # --------------------------------------------------------
    # ENGLISH
    # --------------------------------------------------------

    if (
        "english mode" in command
        or "english mod" in command
        or "speak english" in command
        or "switch to english" in command
    ):

        set_language("english")
        set_listen_language("english")

        speak(
            "English mode activated."
        )

        continue


    # --------------------------------------------------------
    # HINDI
    # --------------------------------------------------------

    if (
        "hindi mode" in command
        or "hindi mod" in command
        or "speak hindi" in command
        or "switch to hindi" in command
    ):

        set_language("hindi")
        set_listen_language("hindi")

        speak(
            "हिंदी मोड सक्रिय कर दिया गया है।"
        )

        continue


    # --------------------------------------------------------
    # MARATHI
    # --------------------------------------------------------

    if (
        "marathi mode" in command
        or "marathi mod" in command
        or "speak marathi" in command
        or "switch to marathi" in command
    ):

        set_language("marathi")
        set_listen_language("marathi")

        speak(
            "मराठी मोड सक्रिय केला आहे."
        )

        continue


    # ========================================================
    # CURRENT LANGUAGE
    # ========================================================

    if (
        "which language" in command
        or "current language" in command
        or "what language" in command
    ):

        language = get_language()

        if language == "hindi":

            response = "वर्तमान भाषा हिंदी है।"

        elif language == "marathi":

            response = "सध्याची भाषा मराठी आहे।"

        else:

            response = "The current language is English."

        speak(response)

        continue


    # ========================================================
    # STOP
    # ========================================================

    if command in [
        "stop",
        "exit",
        "quit",
        "goodbye"
    ]:

        speak("Goodbye.")

        print(
            "JARVIS: Goodbye."
        )

        break


    # ========================================================
    # COMMAND INTERPRETER
    # ========================================================

    try:

        intent = interpret_command(command)

    except Exception as error:

        print(
            "Command interpreter error:",
            error
        )

        intent = None


    # ========================================================
    # CALCULATOR
    # ========================================================

    if intent == "calculator":

        speak(
            "Opening calculator."
        )

        open_calculator()

        continue


    # ========================================================
    # CHROME
    # ========================================================

    if intent == "chrome":

        speak(
            "Opening Chrome."
        )

        open_chrome()

        continue


    # ========================================================
    # NOTEPAD
    # ========================================================

    if intent == "notepad":

        speak(
            "Opening Notepad."
        )

        open_notepad()

        continue


    # ========================================================
    # SCREENSHOT
    # ========================================================

    if intent == "screenshot":

        speak(
            "Taking a screenshot."
        )

        try:

            path = take_screenshot()

            print(
                "Screenshot saved:",
                path
            )

            speak(
                "Screenshot saved."
            )

        except Exception as error:

            print(
                "Screenshot error:",
                error
            )

            speak(
                "I could not take the screenshot."
            )

        continue


    # ========================================================
    # TIME
    # ========================================================

    if intent == "time":

        response = get_time()

        if get_language() == "hindi":

            speak(
                f"अभी समय {response} है।"
            )

        elif get_language() == "marathi":

            speak(
                f"आत्ता वेळ {response} आहे."
            )

        else:

            speak(
                f"The time is {response}."
            )

        continue


    # ========================================================
    # DATE
    # ========================================================

    if intent == "date":

        response = get_date()

        if get_language() == "hindi":

            speak(
                f"आज की तारीख {response} है।"
            )

        elif get_language() == "marathi":

            speak(
                f"आजची तारीख {response} आहे."
            )

        else:

            speak(
                f"Today's date is {response}."
            )

        continue


    # ========================================================
    # BATTERY
    # ========================================================

    if intent == "battery":

        response = get_battery()

        speak(response)

        continue


    # ========================================================
    # CPU
    # ========================================================

    if intent == "cpu":

        response = get_cpu()

        speak(response)

        continue


    # ========================================================
    # RAM
    # ========================================================

    if intent == "ram":

        response = get_ram()

        speak(response)

        continue


    # ========================================================
    # STORAGE
    # ========================================================

    if intent == "storage":

        response = get_disk()

        speak(response)

        continue


    # ========================================================
    # INTERNET
    # ========================================================

    if intent == "internet":

        response = check_internet()

        speak(response)

        continue


    # ========================================================
    # IP ADDRESS
    # ========================================================

    if intent == "ip":

        response = get_ip()

        speak(response)

        continue


    # ========================================================
    # HOSTNAME
    # ========================================================

    if intent == "hostname":

        hostname = get_hostname()

        speak(
            f"Your computer name is {hostname}."
        )

        continue


    # ========================================================
    # WEB SEARCH
    # ========================================================

    if "search for" in command:

        query = command.replace(
            "search for",
            "",
            1
        ).strip()

        if query:

            speak(
                f"Searching for {query}."
            )

            try:

                search_web(query)

            except Exception as error:

                print(
                    "Search error:",
                    error
                )

                speak(
                    "I could not perform the search."
                )

        else:

            speak(
                "What should I search for?"
            )

        continue


    # ========================================================
    # DOWNLOADS
    # ========================================================

    if "open downloads" in command:

        speak(
            "Opening Downloads."
        )

        open_downloads()

        continue


    # ========================================================
    # DOCUMENTS
    # ========================================================

    if "open documents" in command:

        speak(
            "Opening Documents."
        )

        open_documents()

        continue


    # ========================================================
    # DESKTOP
    # ========================================================

    if "open desktop" in command:

        speak(
            "Opening Desktop."
        )

        open_desktop()

        continue


    # ========================================================
    # PICTURES
    # ========================================================

    if "open pictures" in command:

        speak(
            "Opening Pictures."
        )

        open_folder("pictures")

        continue


    # ========================================================
    # MUSIC
    # ========================================================

    if "open music" in command:

        speak(
            "Opening Music."
        )

        open_folder("music")

        continue


    # ========================================================
    # VIDEOS
    # ========================================================

    if "open videos" in command:

        speak(
            "Opening Videos."
        )

        open_folder("videos")

        continue


    # ========================================================
    # REMINDER
    # ========================================================

    if "remind me to" in command:

        try:

            reminder_text = command.split(
                "remind me to",
                1
            )[1].strip()

            if " in " in reminder_text:

                message, time_text = (
                    reminder_text.rsplit(
                        " in ",
                        1
                    )
                )

                message = message.strip()
                time_text = time_text.strip()

                # -----------------------------
                # MINUTES
                # -----------------------------

                if "minute" in time_text:

                    number = int(
                        time_text.split()[0]
                    )

                    add_reminder(
                        message,
                        number
                    )

                    if get_language() == "hindi":

                        speak(
                            f"ठीक है। मैं आपको "
                            f"{number} मिनट में याद दिलाऊंगा।"
                        )

                    elif get_language() == "marathi":

                        speak(
                            f"ठीक आहे. मी तुम्हाला "
                            f"{number} मिनिटांनी आठवण करून देईन."
                        )

                    else:

                        speak(
                            f"Okay. I will remind you "
                            f"in {number} minutes."
                        )

                # -----------------------------
                # HOURS
                # -----------------------------

                elif "hour" in time_text:

                    number = int(
                        time_text.split()[0]
                    )

                    add_reminder(
                        message,
                        number * 60
                    )

                    if get_language() == "hindi":

                        speak(
                            f"ठीक है। मैं आपको "
                            f"{number} घंटे में याद दिलाऊंगा।"
                        )

                    elif get_language() == "marathi":

                        speak(
                            f"ठीक आहे. मी तुम्हाला "
                            f"{number} तासांनी आठवण करून देईन."
                        )

                    else:

                        speak(
                            f"Okay. I will remind you "
                            f"in {number} hours."
                        )

                else:

                    speak(
                        "Please specify minutes or hours."
                    )

            else:

                speak(
                    "Please tell me when to remind you."
                )

        except (
            ValueError,
            IndexError
        ):

            speak(
                "I couldn't understand the reminder time."
            )

        continue


    # ========================================================
    # LOCK COMPUTER
    # ========================================================

    if "lock computer" in command:

        speak(
            "Locking the computer."
        )

        lock_computer()

        continue


    # ========================================================
    # OLLAMA AI BRAIN
    # ========================================================

    print()
    print(
        "JARVIS: Thinking..."
    )

    try:

        answer = ask_ollama(
            command,
            get_language()
        )

        print()
        print("JARVIS:")
        print(answer)
        print()

        speak(answer)

    except Exception as error:

        print()
        print("Ollama Error:")
        print(error)
        print()

        speak(
            "I could not connect to my local AI brain."
        )