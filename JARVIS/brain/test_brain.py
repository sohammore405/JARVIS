from ai_brain import ask_ai


print("JARVIS AI Brain Test")
print("--------------------")

question = input("Ask JARVIS: ")

try:
    answer = ask_ai(question)

    print("\nJARVIS:")
    print(answer)

except Exception as error:
    print("\nAI ERROR:")
    print(error)
    