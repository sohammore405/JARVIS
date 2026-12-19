import webbrowser
from urllib.parse import quote


def search_web(query):
    url = "https://www.google.com/search?q=" + quote(query)
    webbrowser.open(url)