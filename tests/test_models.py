import pytest
from todo import models

@pytest.fixture(autouse=True)
def reset_data():
    models.tasks.clear()
    models.global_id = 1

def test_add_task():
    task = models.add_task("Write tests")
    assert task["id"] == 1
    assert task["description"] == "Write tests"
    assert task["status"] == "pending"
    assert models.tasks[0]["description"] == "Write tests"

def test_complete_task():
    models.add_task("Do homework")
    task, msg = models.complete_task(1)
    assert task["status"] == "done"
    assert "completed" in msg

def test_complete_invalid_id():
    task, msg = models.complete_task(99)
    assert task is None
    assert "not found" in msg

def test_delete_task():
    models.add_task("Temp task")
    task, msg = models.delete_task(1)
    assert task["description"] == "Temp task"
    assert len(models.tasks) == 0

def test_edit_task():
    models.add_task("Old description")
    task, msg = models.edit_task(1, "New description")
    assert task["description"] == "New description"
    assert "updated" in msg
