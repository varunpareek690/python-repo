from flask import Flask, jsonify, request
from todo.models import TaskManager

app = Flask(__name__)
manager = TaskManager()

@app.route("/tasks", methods=["GET"])
def get_tasks():
    tasks = manager.list()
    return jsonify([t.__dict__ for t in tasks])

@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.json
    task = manager.add(data["description"])
    return jsonify(task.__dict__), 201

@app.route("/tasks/<int:task_id>/complete", methods=["PATCH"])
def complete_task(task_id):
    task, msg = manager.complete(task_id)
    if not task:
        return jsonify({"error": msg}), 404
    return jsonify(task.__dict__)

@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    task, msg = manager.delete(task_id)
    if not task:
        return jsonify({"error": msg}), 404
    return jsonify({"message": msg})

@app.route("/tasks/<int:task_id>", methods=["PATCH"])
def edit_task(task_id):
    data = request.json
    task, msg = manager.edit(task_id, data["description"])
    if not task:
        return jsonify({"error": msg}), 404
    return jsonify(task.__dict__)

if __name__ == "__main__":
    app.run(debug=True)