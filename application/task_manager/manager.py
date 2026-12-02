from .tasks.task import task

class task_manager:
    def __init__(self):
        self.__task_list = []

    def add_task(self, description:str) -> None:
        self.__task_list.append(task(len(self.__task_list),description))

    def update_task(self) -> None:
        pass

    def delete_task(self) -> None:
        pass

    def list_tasks(self) -> None:
        for task in self.__task_list:
            print(task)
    
    def list_task_by_status(self, status: str) -> None:
        for task in self.__task_list:
            if task.get_status() == status:
                print(task)