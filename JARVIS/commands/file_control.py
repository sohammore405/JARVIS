import os


def open_folder(folder_name):

    home = os.path.expanduser("~")

    folders = {
        "downloads": os.path.join(home, "Downloads"),
        "documents": os.path.join(home, "Documents"),
        "desktop": os.path.join(home, "Desktop"),
        "pictures": os.path.join(home, "Pictures"),
        "music": os.path.join(home, "Music"),
        "videos": os.path.join(home, "Videos"),
    }

    path = folders.get(folder_name.lower())

    if path and os.path.exists(path):
        os.startfile(path)
        return True

    return False