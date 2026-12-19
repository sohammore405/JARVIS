def interpret_command(command):
    command = command.lower().strip()

    # Calculator
    if any(word in command for word in [
        "calculator",
        "calculate something",
        "do a calculation"
    ]):
        return "calculator"

    # Chrome
    if any(word in command for word in [
        "open chrome",
        "launch chrome",
        "start chrome",
        "open browser",
        "launch browser"
    ]):
        return "chrome"

    # Notepad
    if any(word in command for word in [
        "open notepad",
        "launch notepad",
        "start notepad"
    ]):
        return "notepad"

    # Screenshot
    if any(word in command for word in [
        "take a screenshot",
        "take screenshot",
        "capture my screen",
        "capture screen",
        "screenshot"
    ]):
        return "screenshot"

    # Battery
    if any(word in command for word in [
        "battery",
        "battery percentage",
        "battery level",
        "how much battery"
    ]):
        return "battery"

    # CPU
    if any(word in command for word in [
        "cpu",
        "processor usage",
        "cpu usage"
    ]):
        return "cpu"

    # RAM
    if any(word in command for word in [
        "ram",
        "ram usage",
        "memory usage",
        "how much memory"
    ]):
        return "ram"

    # Storage
    if any(word in command for word in [
        "storage",
        "disk space",
        "free space",
        "hard drive space"
    ]):
        return "storage"

    # Internet
    if any(word in command for word in [
        "internet connection",
        "internet working",
        "am i connected",
        "internet status"
    ]):
        return "internet"

    # IP address
    if any(word in command for word in [
        "ip address",
        "my ip"
    ]):
        return "ip"

    # Computer name
    if any(word in command for word in [
        "computer name",
        "hostname",
        "name of my computer"
    ]):
        return "hostname"

    # Time
    if any(word in command for word in [
        "what time",
        "current time",
        "tell me the time"
    ]):
        return "time"

    # Date
    if any(word in command for word in [
        "what date",
        "today's date",
        "today date"
    ]):
        return "date"

    # Unknown command
    return None