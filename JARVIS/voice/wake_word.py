def is_wake_word(command):
    command = command.lower().strip()

    if "jarvis" in command:
        return True

    return False