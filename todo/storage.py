import json

FILENAME = "tasks.json"

def save_tasks(data: dict):
    with open(FILENAME, "w") as f:
        json.dump(data, f, indent=2)

def load_tasks():
    try:
        with open(FILENAME, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"tasks": [], "global_id": 1}
