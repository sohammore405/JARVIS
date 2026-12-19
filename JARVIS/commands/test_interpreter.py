from commands.command_interpreter import interpret_command


tests = [
    "Could you open my calculator?",
    "Please launch Chrome",
    "Can you take a screenshot for me?",
    "How much battery do I have?",
    "How much RAM am I using?",
    "Tell me the current time"
]


for command in tests:

    result = interpret_command(command)

    print(f"{command}")
    print(f"  → {result}")
    print()