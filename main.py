import json

FILENAME = "tasks.json"
tasks = []


def add_task(description):
    task = {
        "id":len(tasks)+1,
        "description":description,
        "status":"pending"
    }
    tasks.append(task)
    save_tasks()

def save_tasks():
    with open(FILENAME,"w") as f:
        json.dump(tasks,f,indent=2)
        
def load_tasks():
    global tasks
    try:
        with open(FILENAME, "r") as f:
            tasks=json.load(f)
            
    except FileNotFoundError:
        tasks=[]
        








load_tasks()
print("========================================================================")
print("Welcome to To do app")
print("========================================================================\n\n")
while True:
    command = input("Enter command (add/list/quit): ").strip().lower()
    if command == "add":
        desc = input("Enter task description: \n")
        add_task(desc)
        print("Task added successfully!")
        
    elif command=="list":
        if not tasks:
            print("No tasks yet")
        else:
            for task in tasks:
                print(f"{task['id']}. {task['description']} [{task['status']}]")
    elif command == "quit":
        print("Bye 👋")
        break

    else:
        print("Unknown command. Try add/list/quit.")
        