from openai import OpenAI
import os


# Create OpenAI client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def ask_ai(question):

    response = client.responses.create(
        model="gpt-4o-mini",
        input=[
            {
                "role": "system",
                "content": (
                    "You are JARVIS, a helpful personal AI assistant. "
                    "Give clear and concise answers."
                )
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response.output_text
