import socket


def get_hostname():
    return socket.gethostname()


def get_ip():
    try:
        hostname = socket.gethostname()
        ip = socket.gethostbyname(hostname)

        return f"Your local IP address is {ip}."

    except Exception:
        return "I could not find your local IP address."


def check_internet():
    try:
        socket.create_connection(
            ("8.8.8.8", 53),
            timeout=3
        )

        return "Your internet connection is working."

    except OSError:
        return "Your internet connection appears to be unavailable."