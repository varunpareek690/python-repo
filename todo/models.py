from dataclasses import dataclass
from datetime import datetime
import uuid
import sqlite3
import json
from typing import List
from pathlib import Path
@dataclass
class Task:
    id:int
    description: str = ""    
    status: str = "pending"
    

class TaskManager:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks: list[Task] = []
        self.global_id:int=1
        self.load()
        
    def save(self):
        """Save tasks and global_id to JSON file"""
        data = {
            "tasks": [task.__dict__ for task in self.tasks],  # convert Task objects to dicts
            "global_id": self.global_id
        }
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=2)
        
    def load(self):
        """Load tasks and global_id from JSON file"""
        if not Path(self.filename).exists():
            self.tasks = []
            self.global_id = 1
            return

        with open(self.filename, "r") as f:
            try:
                data = json.load(f)
                self.tasks = [Task(**t) for t in data.get("tasks", [])]
                self.global_id = data.get("global_id", 1)
            except json.JSONDecodeError:
                self.tasks = []
                self.global_id = 1
        
        
    def find_task(self, task_id: int):
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def add(self,description:str):
        task = Task(id = self.global_id,description=description)
        self.tasks.append(task)
        self.global_id+=1
        self.save()
        return task
    
    def complete(self, task_id:int):
        task = self.find_task(task_id)
        if not task:
            return None, f"❌ No task found with id {task_id}"
        if task.status == "done":
            return task, "✅ Already done"
        task.status = "done"
        self.save()
        return task, "🎉 Task completed"
    
    def delete(self, task_id:int):
        task = self.find_task(task_id)
        if not task:
            return None, f"❌ No task found with id {task_id}"
        self.tasks.remove(task)
        self.save()
        return task, f"🗑️ Task {task_id} deleted successfully"
    
    def edit(self,task_id:int, new_desc:str):
        task = self.find_task(task_id)
        if not task:
            return None, "❌ Task not found"
        task.description = new_desc
        self.save()
        return task, "✏️ Task updated"