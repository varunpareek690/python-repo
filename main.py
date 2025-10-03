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
    global tasks
    found=False
    for task in tasks:
        if task["id"] == task_id:
            if task["status"] == "done":
                print("Already done")
            else:
                task['status'] = "done"
                print("Task done and dusted!")
            found=True
            save_tasks() #important
            break
    if not found:
        print(f"No task found with id {task_id}")
    
def delete_tasks(task_id:int):
    global tasks
    found=False
    for task in tasks:
        if task["id"] == task_id:
            temp_task = task
            tasks.remove(task)
            save_tasks()
            print(f"✅ Task {task_id} deleted successfully: {task['description']}")  
            found=True
            break
    if not found:
        print("No matching entry found!")
        
    
        
def edit_tasks(task_id:int):
    global tasks
    found=False
    for task in tasks:
        if task["id"] == task_id:
            edit_desc = input(f"Enter the new description you want to edit for the task {task_id}\n")
            task["description"] = edit_desc
            save_tasks()
            print(f"✅ Task {task_id} edited successfully: {task['description']}")  
            found=True
            break
    if not found:
        print("No matching entry found!")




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
        if not tasks:
            print("No task to complete!")
        else:
            try: 
                task_id = int(input("Enter the task id you want to complete\n"))
                complete_tasks(task_id)
                
            except ValueError:
                print("❌ Invalid ID. Please enter a number.")
                
    elif command=="delete":
        if not tasks:
            print("No task to delete")
        else:
            try:
                task_id = int(input("Enter the task id you want to delete\n"))
                delete_tasks(task_id)
            except ValueError:
                print("❌ Invalid ID. Please enter a number.")  
                
    elif command=="edit":
        if not tasks:
            print("No task to delete")
        else:
            try:
                 task_id = int(input("Enter the task id you want to edit\n"))
                 edit_tasks(task_id)
            except ValueError:
                print("❌ Invalid ID. Please enter a number.")                 
                      
    elif command == "quit":
        print("Bye 👋")
        break

    else:
        print("Unknown command. Try add/list/quit.")
        