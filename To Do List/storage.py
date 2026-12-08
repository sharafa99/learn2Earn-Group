import json
from pathlib import Path


def load_storage(file_name):
    path = Path(file_name)
    if not path.exists():
        return {}
    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, dict):
            raise ValueError("Task data must be a JSON object.")
        return {str(key): value for key, value in data.items()}
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Could not load tasks: {error}")
        return {}


def save_task(tasks, file_name):
    path = Path(file_name)
    temporary_path = path.with_suffix(path.suffix + ".tmp")
    with temporary_path.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)
    temporary_path.replace(path)
