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
    
    
        








load_tasks()
print("========================================================================")
print("Welcome to To do app")
print("========================================================================\n\n")
while True:
    command = input("Enter command (add/list/complete/delete/quit): ").strip().lower()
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
                             
                      
    elif command == "quit":
        print("Bye 👋")
        break

    else:
        print("Unknown command. Try add/list/quit.")
        