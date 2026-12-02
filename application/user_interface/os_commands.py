import platform, subprocess

class os_commands():
    def __init__(self):
        self.__current_operating_system = platform.system()

    def get_system(self) -> str:
        return self.__current_operating_system

def clear() -> None:
    current_operating_system = platform.system()
    if current_operating_system == "Linux":
        subprocess.run(["clear"])
    elif current_operating_system == "Windows":
        subprocess.run(["cls"])
    else:
        raise Exception("OS has not been accounted for")