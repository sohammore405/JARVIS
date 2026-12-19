import os
import subprocess


def open_downloads():
    downloads = os.path.join(
        os.path.expanduser("~"),
        "Downloads"
    )
    os.startfile(downloads)


def open_documents():
    documents = os.path.join(
        os.path.expanduser("~"),
        "Documents"
    )
    os.startfile(documents)


def open_desktop():
    desktop = os.path.join(
        os.path.expanduser("~"),
        "Desktop"
    )
    os.startfile(desktop)


def lock_computer():
    subprocess.run(
        ["rundll32.exe", "user32.dll,LockWorkStation"]
    )
    