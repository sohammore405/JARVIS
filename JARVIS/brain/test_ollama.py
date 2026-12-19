from ollama_brain import ask_ollama


print("================================")
print("       JARVIS OLLAMA BRAIN")
print("================================")

while True:

    question = input("\nYou: ")

    if question.lower() in ["exit", "quit", "stop"]:
        print("JARVIS: Goodbye.")
        break

    try:

        answer = ask_ollama(question)

        print("\nJARVIS:")
        print(answer)

    except Exception as error:

        print("\nOllama Error:")
        print(error)
        