from .storage import save_tasks, load_tasks

# Global state
data = load_tasks()
tasks = data["tasks"]
global_id = data["global_id"]

def _persist():
    save_tasks({"tasks": tasks, "global_id": global_id})

def find_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None

def add_task(description: str):
    global global_id
    task = {"id": global_id, "description": description, "status": "pending"}
    tasks.append(task)
    global_id += 1
    _persist()
    return task

def complete_task(task_id: int):
    task = find_task(task_id)
    if not task:
        return None, "❌ Task not found"
    if task["status"] == "done":
        return task, "✅ Already done"
    task["status"] = "done"
    _persist()
    return task, "🎉 Task completed"

def delete_task(task_id: int):
    task = find_task(task_id)
    if not task:
        return None, "❌ Task not found"
    tasks.remove(task)
    _persist()
    return task, "🗑️ Task deleted"

def edit_task(task_id: int, new_desc: str):
    task = find_task(task_id)
    if not task:
        return None, "❌ Task not found"
    task["description"] = new_desc
    _persist()
    return task, "✏️ Task updated"
