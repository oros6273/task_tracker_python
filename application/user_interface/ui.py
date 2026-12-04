from .process_user_input import process
from .os_commands import clear

def start() -> None:
    process_input = process()
    clear()
    while True:
        user_input: str = input("task-cli ")
        try:
            process_input.process_input(user_input)
            if user_input == "":
                break
        except Exception as e:
            print(e)
    clear()