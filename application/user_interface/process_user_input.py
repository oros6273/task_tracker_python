from .os_commands import os_commands,clear

class process():
    def __init__(self):
        self.__commands = os_commands()

    def process_input(self, input: str) -> None:
        input_list: list[str] = input.split(" ")
        if input_list[0] == "get" and input_list[1] == "system":
            print(self.__commands.get_system())
        elif input_list[0] == "clear":
            clear()
        elif input_list[0] == "add":
            pass
        elif input_list[0] == "update":
            pass
        elif input_list[0] == "delete":
            pass
        elif input_list[0] == "mark-in-progress":
            pass
        elif input_list[0] == "mark-done":
            pass
        elif input_list[0] == "list":
            pass
        else:
            raise Exception("Not a valid input.")