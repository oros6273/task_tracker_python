from application.task_manager.manager import task_manager
#from application.task_manager.tasks.task import task
import datetime

def test_task_manager():
    manager = task_manager()
    manager.add_task("test1")
    manager.add_task("test2")
    manager.add_task("test3")
    manager.add_task("test4")
    manager.add_task("test5")

    manager.list_tasks()

def test_process_user_input():
    return

def main():
    test_task_manager()

main()