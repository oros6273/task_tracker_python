import json
import subprocess
from application.user_interface.os_commands import pwd
from application.task_manager.tasks.task import task

class file_manager:
    def __init__(self, file_name:str = "tasks.json"):
        self.__current_directory = pwd()
        self.__file_name = file_name

    def write_to_file(self, task_list: list[task]) -> None:
        with open(self.__file_name,"w") as f:
            json.dump(task_list, f, cls=self.__encoder, indent=4)

    def read_from_file(self) -> list[task]:
        with open(self.__file_name,"r") as f:
            task_list:list[task] = json.load(f, object_hook=self.__decoder)
            return task_list

    def file_exists(self) -> bool:
        event_code = None
        try:
            event_code = subprocess.run([f"find {self.__current_directory} {self.__file_name}"],shell=True).returncode
        except Exception as e:
            pass

        if event_code != 0:
            subprocess.run([f"touch {" ".join([self.__current_directory,self.__file_name])}"],shell=True)
            return False
        return True

    class __encoder(json.JSONEncoder):
        def default(self, obj):
            if isinstance(obj, task):
                return {"id":obj.get_id(),"description":obj.get_description(),"createdAt":obj.get_created_at(),"updatedAt":obj.get_updated_at()}
            return super().default(obj)

    def __decoder(self, obj):
        if 'id' in obj and 'description' in obj and 'status' in obj and 'createdAt' in obj and 'updatedAt' in obj:
            return task(obj["id"],obj["description"],obj["status"],obj["createdAt"],obj['updatedAt'])
        return obj