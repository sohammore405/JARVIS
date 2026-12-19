# ============================================================
# JARVIS AI BRAIN
# ============================================================

def think(user_text):
    """
    Temporary AI brain.

    This version works without Ollama.
    Later, we will connect this function to
    Ollama and a local AI model.
    """

    text = user_text.lower().strip()

    # --------------------------------------------------------
    # GREETINGS
    # --------------------------------------------------------

    if any(word in text for word in ["hello", "hi", "hey"]):
        return "Hello. I am JARVIS. I am ready to assist you."

    # --------------------------------------------------------
    # IDENTITY
    # --------------------------------------------------------

    if "who are you" in text:
        return (
            "I am JARVIS, your personal AI assistant. "
            "My goal is to help you control your computer "
            "and answer your questions."
        )

    # --------------------------------------------------------
    # CAPABILITIES
    # --------------------------------------------------------

    if (
        "what can you do" in text
        or "your capabilities" in text
        or "what are your capabilities" in text
    ):
        return (
            "I can currently handle system information, "
            "battery status, network information, screenshots, "
            "web searches, websites, folders, calculations, "
            "and several computer controls."
        )

    # --------------------------------------------------------
    # THANK YOU
    # --------------------------------------------------------

    if (
        "thank you" in text
        or "thanks" in text
    ):
        return "You're welcome."

    # --------------------------------------------------------
    # STATUS
    # --------------------------------------------------------

    if (
        "are you there" in text
        or "are you online" in text
        or "are you working" in text
    ):
        return "Yes. JARVIS is online and ready."

    # --------------------------------------------------------
    # TEMPORARY FALLBACK
    # --------------------------------------------------------

    return (
        "I understand your request, but my full AI brain "
        "is not connected yet. Once Ollama is ready, "
        "I will be able to understand and answer this "
        "type of request more intelligently."
    )


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    print("======================================")
    print("       JARVIS AI BRAIN TEST")
    print("======================================")

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() in ["exit", "quit"]:
            print("AI Brain stopped.")
            break

        response = think(user_input)

        print(f"JARVIS: {response}")
        