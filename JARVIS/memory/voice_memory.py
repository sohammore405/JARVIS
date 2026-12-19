from memory.memory import save_memory, get_memory


def remember_command(command):
    command = command.lower().strip()

    if command.startswith("remember that "):
        information = command.replace("remember that ", "", 1).strip()

    elif command.startswith("remember "):
        information = command.replace("remember ", "", 1).strip()

    else:
        return False

    if information.startswith("my name is "):
        name = information.replace("my name is ", "", 1).strip()

        save_memory("name", name)
        return f"I will remember that your name is {name}."

    return False


def recall_command(command):
    command = command.lower().strip()

    if "what is my name" in command or "do you remember my name" in command:
        name = get_memory("name")

        if name:
            return f"Your name is {name}."

        return "I don't know your name yet."

    return False