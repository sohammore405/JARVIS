import requests


OLLAMA_URL = "http://localhost:11434/api/generate"


def ask_ollama(command, language="english"):

    if language == "marathi":

        instruction = """
You are JARVIS.
You MUST answer the user completely in Marathi.
Use natural, simple Marathi written in Devanagari script.
Do not answer in English unless the user specifically asks for English.
Keep answers clear and conversational.
"""

    elif language == "hindi":

        instruction = """
You are JARVIS.
You MUST answer the user completely in Hindi.
Use natural, simple Hindi written in Devanagari script.
Do not answer in English unless the user specifically asks for English.
Keep answers clear and conversational.
"""

    else:

        instruction = """
You are JARVIS.
Answer the user completely in simple English.
Keep answers clear and conversational.
"""

    prompt = f"""
{instruction}

User:
{command}

JARVIS:
"""

    data = {
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.4
        }
    }

    response = requests.post(
        OLLAMA_URL,
        json=data,
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    return result.get(
        "response",
        "I could not generate a response."
    ).strip()