import json
import os

STORAGE_PATH = "data/storage.json"

def save_all(data):
    try:
        os.makedirs(os.path.dirname(STORAGE_PATH), exist_ok=True)
        with open(STORAGE_PATH, 'w') as f:
            json.dump(data, f, indent=4)
    except IOError as e:
        print(f"Error saving to file: {e}")

def load_all():
    if not os.path.exists(STORAGE_PATH):
        return {"users": [], "projects": [], "tasks": []}
    try:
        with open(STORAGE_PATH, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {"users": [], "projects": [], "tasks": []}