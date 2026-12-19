import json
import os

MEMORY_FILE = os.path.join(
    os.path.dirname(__file__),
    "memory_data.json"
)


def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {}

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}


def save_memory(key, value):
    memories = load_memory()
    memories[key] = value

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memories, file, indent=4)

    return True


def get_memory(key):
    memories = load_memory()
    return memories.get(key)


def delete_memory(key):
    memories = load_memory()

    if key in memories:
        del memories[key]

        with open(MEMORY_FILE, "w", encoding="utf-8") as file:
            json.dump(memories, file, indent=4)

        return True

    return False


def get_all_memories():
    return load_memory()
