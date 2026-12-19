from openai import OpenAI

client = OpenAI()

def speak(text):
    response = client.audio.speech.create(
        model="gpt-4o-mini-tts",
        voice="onyx",
        input=text,
        instructions=(
            "Speak as a premium futuristic AI assistant. "
            "Use a calm, confident, deep male voice. "
            "Speak clearly and naturally. "
            "Use short natural pauses. "
            "Sound intelligent and professional, not robotic."
        )
    )

    response.stream_to_file("jarvis_voice.mp3")
    