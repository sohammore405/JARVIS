import psutil


def get_battery():
    battery = psutil.sensors_battery()

    if battery is None:
        return "Battery information is not available."

    return f"Battery is at {battery.percent:.0f} percent."


def get_cpu():
    usage = psutil.cpu_percent(interval=1)

    return f"CPU usage is {usage:.0f} percent."


def get_ram():
    memory = psutil.virtual_memory()

    used = memory.used / (1024 ** 3)
    total = memory.total / (1024 ** 3)

    return (
        f"RAM usage is {used:.1f} GB "
        f"out of {total:.1f} GB."
    )


def get_disk():
    disk = psutil.disk_usage("C:\\")

    free = disk.free / (1024 ** 3)
    total = disk.total / (1024 ** 3)

    return (
        f"You have {free:.1f} GB free "
        f"out of {total:.1f} GB on the C drive."
    )