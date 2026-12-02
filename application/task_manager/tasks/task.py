import datetime

class task:
    def __init__(self, id: str, description: str):
        self.__id:int = id
        self.__description:str = description
        self.__status:str = "todo"
        self.__createdAt = datetime.datetime.now()
        self.__updatedAt = datetime.datetime.now()

    def get_id(self) -> str:
        return self.__id

    def get_description(self) -> int:
        return self.__description

    def get_status(self) -> str:
        return self.__status

    def get_created_at(self) -> datetime:
        return self.__createdAt

    def get_updated_at(self) -> datetime:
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
            self.__updatedAt = datetime.datetime.now()
