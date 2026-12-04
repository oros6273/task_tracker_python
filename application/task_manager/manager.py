from .tasks.task import task

class task_manager:
    def __init__(self):
        self.__task_list = []

    def add_task(self, description:str) -> None:
        self.__task_list.append(task(str(len(self.__task_list)),description))

    def update_task_description(self, id: str, new_description: str) -> None:
        specified_task = self.__get_task(id)
        specified_task.update_description(new_description)

    def update_task_status(self, id: str, new_status: str) -> None:
        specified_task = self.__get_task(id)
        specified_task.update_task_status(new_status)

    def delete_task(self, id: str) -> None:
        specified_task = self.__get_task(id)
        self.__task_list.remove(specified_task)

    def list_tasks(self) -> None:
        for task in self.__task_list:
            print(task)
    
    def list_task_by_status(self, status: str) -> None:
        for task in self.__task_list:
            if task.get_status() == status:
                print(task)

    def __get_task(self, id: str) -> task:
        for task in self.__task_list:
            if task.get_id() == id:
                return task
        raise Exception("Not a valid ID")

    def get_task_list(self) -> list[task]:
        return self.__task_list

    def set_task_list(self, new_task_list) -> None:
        self.__task_list = new_task_list