import platform, subprocess

current_operating_system = platform.system()

class os_commands():
    def __init__(self):
        self.__current_operating_system = platform.system()

    def get_system(self) -> str:
        return self.__current_operating_system

def clear() -> None:
    #current_operating_system = platform.system()
    if current_operating_system == "Linux":
        subprocess.run(["clear"])
    elif current_operating_system == "Windows":
        subprocess.run(["cls"])
    else:
        raise Exception("OS has not been accounted for")

def pwd() -> str:
    current_directory = None
    if current_operating_system == "Linux":
        current_directory = str(subprocess.check_output(["pwd"]))
    elif current_operating_system == "Windows":
        current_directory = str(subprocess.check_output(["cd"]))
    else:
        raise Exception("OS has not been accounted for")

    return current_directory[2:len(current_directory)-3]

