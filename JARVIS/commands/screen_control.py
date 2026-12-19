import pyautogui
import os
from datetime import datetime


def take_screenshot():
    folder = os.path.join(
        os.path.expanduser("~"),
        "Pictures",
        "JARVIS"
    )

    os.makedirs(folder, exist_ok=True)

    filename = datetime.now().strftime(
        "screenshot_%Y%m%d_%H%M%S.png"
    )

    path = os.path.join(folder, filename)

    screenshot = pyautogui.screenshot()
    screenshot.save(path)

    return path
