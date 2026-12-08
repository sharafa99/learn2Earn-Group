import json
from pathlib import Path


def load_storage(file_name):
    storage_path = Path(file_name)
    if not storage_path.exists():
        return {}
    try:
        with storage_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, dict):
            raise ValueError("Expense data must be a JSON object.")
        return {str(key): value for key, value in data.items()}
    except (json.JSONDecodeError, OSError, ValueError) as error:
        print(f"Could not load expense data: {error}")
        return {}


def save_expense(expenses, file_name):
    path = Path(file_name)
    temporary_path = path.with_suffix(path.suffix + ".tmp")
    with temporary_path.open("w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)
    temporary_path.replace(path)
