import json

FILENAME = "tasks.json"
tasks = []
global_id = 1

def add_task(description):
    global global_id,tasks
    task = {
        "id":global_id,
        "description":description,
        "status":"pending"
    }
    tasks.append(task)
    global_id+=1
    save_tasks()

def save_tasks():
    data = {
        "global_id": global_id,
        "tasks": tasks
    }
    with open(FILENAME,"w") as f:
        json.dump(data,f,indent=2)
        
def load_tasks():
    global tasks,global_id
    try:
        with open(FILENAME, "r") as f:
            
            data=json.load(f)
            tasks = data.get("tasks", [])
            global_id = data.get("global_id", 1)
            
    except FileNotFoundError:
        tasks=[]
        global_id=1
        
def complete_tasks(task_id:int):
    task = find_task(task_id)
    if not task:
        print(f"No task found with id {task_id}")
        return
    
    if task["status"] == "done":
        print("Already done ✅")
    else:
        task["status"] = "done"
        print("Task done and dusted! 🎉")
    save_tasks()
    
def delete_tasks(task_id:int):
    task = find_task(task_id)
    if not task:
        print(f"No task found with id {task_id}")
        return
    
    tasks.remove(task)
    print(f"The task, {task["description"]} is successfully deleted from tasks")
    save_tasks()
        
    
        
def edit_tasks(task_id:int):
    task = find_task(task_id)
    if not task:
        print(f"No task found with id {task_id}")
        return
    new_desc = input(f"Enter the new description for task {task_id} (current: {task['description']}):\n")
    task["description"] = new_desc
    save_tasks()
    print(f"✅ Task {task_id} edited successfully: {task['description']}")


def get_task_id(prompt):
    if not tasks:
        print("No tasks available!")
        return None
    try:
        return int(input(prompt))
    except ValueError:
        print("❌ Invalid ID. Please enter a number.")
        return None


def find_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


load_tasks()
print("========================================================================")
print("Welcome to To do app")
print("========================================================================\n\n")
while True:
    command = input("Enter command (add/list/complete/delete/edit/quit): ").strip().lower()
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
                
    elif command=="complete":
        task_id = get_task_id("Enter the task id you want to delete\n")
        if task_id:
            complete_tasks(task_id)
                
    elif command == "delete":
        task_id = get_task_id("Enter the task id you want to delete\n")
        if task_id:
            delete_tasks(task_id)
   
    elif command=="edit":
        task_id = get_task_id("Enter the task id you want to delete\n")
        if task_id:
            edit_tasks(task_id)                 
                      
    elif command == "quit":
        print("Bye 👋")
        break

    else:
        print("Unknown command. Try add/list/quit.")
        