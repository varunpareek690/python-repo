#cli.py
from .models import TaskManager

def run():
    print("========================================================================")
    print("Welcome to To-do app")
    print("========================================================================\n\n")
    
    manager = TaskManager()

    while True:
        command = input("Enter command (add/list/complete/delete/edit/quit): ").strip().lower()

        if command == "add":
            desc = input("Enter task description: \n")
            task = manager.add(desc)
            print(f"✅ Added: {task.description}")

        elif command == "list":
            tasks = manager.list()
            if not tasks:
                print("No tasks yet")
            else:
                print("\n📋 Tasks:")
                for task in tasks:
                    status_symbol = "✅" if task.status == "done" else "⌛"
                    print(f"{task.id:>3} | {task.description:<30} [{status_symbol}]")

        elif command == "complete":
            try:
                task_id = int(input("Enter the task id you want to complete\n"))
                task,msg = manager.complete(task_id)
                print(msg)
            except ValueError:
                print("❌ Invalid ID. Please enter a number.")

        elif command == "delete":
            try:
                task_id = int(input("Enter the task id you want to delete\n"))
                task, msg = manager.delete(task_id)
                print(msg)
            except ValueError:
                print("❌ Invalid ID. Please enter a number.")

        elif command == "edit":
            try:
                task_id = int(input("Enter the task id you want to edit\n"))
                new_desc = input("Enter the new description: \n")
                task, msg = manager.edit(task_id, new_desc)
                print(msg)
            except ValueError:
                print("❌ Invalid ID. Please enter a number.")

        elif command == "quit":
            print("👋 Bye")
            break

        else:
            print("Unknown command. Try add/list/complete/delete/edit/quit.")
