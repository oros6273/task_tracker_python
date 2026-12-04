from application.task_manager.manager import task_manager
#from application.task_manager.tasks.task import task
import datetime
from application.user_interface.process_user_input import process
from file_system.manager import *
from application.user_interface.os_commands import *
import json

def test_task_manager():
    manager = task_manager()
    manager.add_task("test1")
    manager.add_task("test2")
    manager.add_task("test3")
    manager.add_task("test4")
    manager.add_task("test5")

    manager.list_tasks()

def test_process_user_input():
    process_input = process()
    process_input.process_input('add "mark-in-progress test"')
    process_input.process_input('add "todo test"')
    process_input.process_input('add "mark-done test"')
    process_input.process_input('update 0 "buy groceries and cook dinner"')
    #process_input.process_input("list")
    #process_input.process_input("delete 0")
    process_input.process_input("mark-in-progress 1")
    process_input.process_input("mark-done 2")
    #print("Removed task")
    process_input.process_input("list")
    print("")
    process_input.process_input("list done")
    print("")
    process_input.process_input("list todo")
    print("")
    process_input.process_input("list in-progress")

def test_file_manager():
    manager = task_manager()
    fileManager = file_manager()
    manager.add_task("test1")
    manager.add_task("test2")
    manager.add_task("test3")
    manager.add_task("test4")
    manager.add_task("test5")

    fileManager.write_to_file(manager.get_task_list())
    fileManager.read_from_file()

def main():
    test_file_manager()


main()
