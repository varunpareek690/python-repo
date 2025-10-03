import json
import pytest
from todo import storage

def test_save_and_load(tmp_path):
    test_file = tmp_path / "tasks.json"
    data = {"tasks": [{"id": 1, "description": "Test", "status": "pending"}], "global_id": 2}
    
    storage.FILENAME = str(test_file)  # override filename
    storage.save_tasks(data)
    
    loaded = storage.load_tasks()
    assert loaded == data

def test_load_missing_file(tmp_path):
    storage.FILENAME = str(tmp_path / "missing.json")
    data = storage.load_tasks()
    assert data == {"tasks": [], "global_id": 1}

def test_load_malformed_json(tmp_path):
    bad_file = tmp_path / "bad.json"
    bad_file.write_text("{not: valid json}")
    storage.FILENAME = str(bad_file)
    with pytest.raises(json.JSONDecodeError):
        _ = storage.load_tasks()
