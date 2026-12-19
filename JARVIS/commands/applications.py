import subprocess


def open_calculator():
    subprocess.Popen("calc.exe")


def open_notepad():
    subprocess.Popen("notepad.exe")


def open_chrome():
    subprocess.Popen("cmd /c start chrome", shell=True)