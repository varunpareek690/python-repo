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
    def __init__(self, db_path = "tasks.db"):
        self.conn = sqlite3.connect(db_path,check_same_thread=False)
        self._create_table()
        # self.filename = filename
        # self.tasks: list[Task] = []
        # self.global_id:int=1
        # self.load()
        
    def _create_table(self):
        self.conn.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            status TEXT NOT NULL
        )
        """
        )
    # def save(self):
    #     """Save tasks and global_id to JSON file"""
    #     data = {
    #         "tasks": [task.__dict__ for task in self.tasks],  # convert Task objects to dicts
    #         "global_id": self.global_id
    #     }
    #     with open(self.filename, "w") as f:
    #         json.dump(data, f, indent=2)
        
    # def load(self):
    #     """Load tasks and global_id from JSON file"""
    #     if not Path(self.filename).exists():
    #         self.tasks = []
    #         self.global_id = 1
    #         return

    #     with open(self.filename, "r") as f:
    #         try:
    #             data = json.load(f)
    #             self.tasks = [Task(**t) for t in data.get("tasks", [])]
    #             self.global_id = data.get("global_id", 1)
    #         except json.JSONDecodeError:
    #             self.tasks = []
    #             self.global_id = 1
        
        
    def list(self):
        cur = self.conn.cursor()
        cur.execute("SELECT id, description, status FROM tasks")
        rows = cur.fetchall()
        return [Task(*row) for row in rows]
        
    def get_task(self, task_id: int):
        cur = self.conn.cursor()
        cur.execute("SELECT id, description, status FROM tasks WHERE id=?", (task_id,))
        row = cur.fetchone()
        if row:
            return Task(*row)
        return None

    def add(self,description:str):
        curr = self.conn.cursor()
        curr.execute("INSERT INTO tasks (description, status) VALUES (?,?)", (description, "pending"))
        
        self.conn.commit()
        task_id = curr.lastrowid
        return Task(id=task_id, description=description)
        
    
    def complete(self, task_id:int):
        cur = self.conn.cursor()
        cur.execute("UPDATE tasks SET status='done' WHERE id=?", (task_id,))
        self.conn.commit()
        return self.get_task(task_id), "🎉 Task completed"
        # task = self.find_task(task_id)
        # if not task:
        #     return None, f"❌ No task found with id {task_id}"
        # if task.status == "done":
        #     return task, "✅ Already done"
        # task.status = "done"
        # self.save()
        # return task, "🎉 Task completed"
    
    # def delete(self, task_id:int):
    #     task = self.find_task(task_id)
    #     if not task:
    #         return None, f"❌ No task found with id {task_id}"
    #     self.tasks.remove(task)
    #     self.save()
    #     return task, f"🗑️ Task {task_id} deleted successfully"

    def delete(self, task_id: int):
        cur = self.conn.cursor()
        # Check if the task exists first
        cur.execute("SELECT description FROM tasks WHERE id=?", (task_id,))
        row = cur.fetchone()
        if not row:
            return None, f"❌ No task found with id {task_id}"

        # Delete the task
        cur.execute("DELETE FROM tasks WHERE id=?", (task_id,))
        self.conn.commit()
        return Task(id=task_id, description=row[0]), f"🗑️ Task {task_id} deleted successfully"
    
    # def edit(self,task_id:int, new_desc:str):
    #     task = self.find_task(task_id)
    #     if not task:
    #         return None, "❌ Task not found"
    #     task.description = new_desc
    #     self.save()
    #     return task, "✏️ Task updated"
    def edit(self, task_id: int, new_desc: str):
        cur = self.conn.cursor()
        # Check if the task exists
        cur.execute("SELECT id FROM tasks WHERE id=?", (task_id,))
        if not cur.fetchone():
            return None, "❌ Task not found"

        # Update the description
        cur.execute("UPDATE tasks SET description=? WHERE id=?", (new_desc, task_id))
        self.conn.commit()
        
        return self.get_task(task_id), f"✏️ Task {task_id} updated"
