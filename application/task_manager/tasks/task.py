import datetime
import json

class task:
    def __init__(self, id: str, description: str, status:None|str=None, createdAt:None|str=None, updatedAt:None|str=None):
        self.__id:str = id
        self.__description:str = description
        if status == None and createdAt == None and updatedAt == None:    
            self.__status:str = "todo"
            self.__createdAt:str = str(datetime.datetime.now())
            self.__updatedAt:str = self.__createdAt
        else:
            self.__status:str = status
            self.__createdAt:str = createdAt
            self.__updatedAt:str = updatedAt

    def get_id(self) -> str:
        return self.__id

    def get_description(self) -> str:
        return self.__description

    def get_status(self) -> str:
        return self.__status

    def get_created_at(self) -> str:
        return self.__createdAt

    def get_updated_at(self) -> str:
        return self.__updatedAt

    def update_task_status(self, status: str) -> None:
        self.__status = status
        self.__update_time()

    def update_description(self, new_description: str) -> None:
        self.__description = new_description
        self.__update_time()

    def __str__(self) -> str:
        return f"id: {self.__id}\ndescription: {self.__description}\nstatus: {self.__status}\ncreatedAt: {self.__createdAt}\nupdatedAt: {self.__updatedAt}"

    def __update_time(self) -> None:
            self.__updatedAt = str(datetime.datetime.now())