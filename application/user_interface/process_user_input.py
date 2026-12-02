from .os_commands import os_commands,clear
from ..task_manager.manager import task_manager
import re

class process():
    def __init__(self):
        self.__commands = os_commands()
        self.__task_manager = task_manager()

    def process_input(self, input: str) -> None:
        input_list: list[str] = input.split(" ")
        if (input_list[0] == "get" and input_list[1] == "system") and len(input_list) == 2:
            print(self.__commands.get_system())
        elif input_list[0] == "clear" and len(input_list) == 1:
            clear()
        elif input_list[0] == "add" and len(input.list) > 2:
            processed__input_string = self.__process_list_into_string(input_list,1)
            if processed__input_string != "":
                self.__task_manager.add_task(processed__input_string)
        elif (input_list[0] == "update" and re.search("\d+",input_list[1]) != None) and len(input.list) > 2:
            processed__input_string = self.__process_list_into_string(input_list,2)
            if processed__input_string != "":
                self.__task_manager.update_task_description(input_list[1],processed__input_string)
        elif (input_list[0] == "delete" and re.search("\d+",input_list[1]) != None) and len(input.list) == 2:
            self.__task_manager.delete_task(input_list[1])
        elif ((input_list[0] == "mark-in-progress" | input_list[0] == "mark-done") and re.search("\d+",input_list[1]) != None) and len(input.list) == 2:
            self.__task_manager.update_task_status(input_list[1],input_list[0])
        elif (input_list[0] == "list" and (input_list[1]=="done" | input_list[1]=="todo" | input_list[1]=="in-progress") and len(input.list) == 2)|input_list[0] == "list" and len(input_list) == 1:
            match len(input_list):
                case 2:
                    self.__task_manager.list_task_by_status(input_list[1])
                case 1:
                    self.__task_manager.list_tasks()
        
        raise Exception("Not a valid input.")

    def __process_list_into_string(self, input_list: list[str], start_position: int) -> str:
        input_list_copy = input_list[start_position:]
        joined_input_list = " ".join(input_list_copy)
        joined_input_list_length = len(joined_input_list)
        if joined_input_list.find(0,0) != -1 and joined_input_list.find(joined_input_list_length,joined_input_list_length) != -1:
            return joined_input_list[1:joined_input_list_length]
        return ""