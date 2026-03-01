import json
import os

STORAGE_PATH = "data/storage.json"

def save_all(data): # <--- Ensure this is 'save_all'
    """Saves dictionary data to JSON."""
    try:
        os.makedirs(os.path.dirname(STORAGE_PATH), exist_ok=True)
        with open(STORAGE_PATH, 'w') as f:
            json.dump(data, f, indent=4)
    except IOError as e:
        print(f"❌ Error saving to file: {e}")

def load_all(): # <--- Ensure this is 'load_all'
    """Loads data from JSON or returns default structure."""
    if not os.path.exists(STORAGE_PATH):
        return {"users": []}
    try:
        with open(STORAGE_PATH, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {"users": []}