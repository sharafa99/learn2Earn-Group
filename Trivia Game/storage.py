import json
from pathlib import Path


def load_scores(file_name):
    path = Path(file_name)
    if not path.exists():
        return []
    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, list) else []
    except (OSError, json.JSONDecodeError):
        print("Score file could not be read; starting with an empty score list.")
        return []


def save_score(result, file_name):
    scores = load_scores(file_name)
    scores.append(result)
    path = Path(file_name)
    temporary_path = path.with_suffix(path.suffix + ".tmp")
    with temporary_path.open("w", encoding="utf-8") as file:
        json.dump(scores, file, indent=4)
    temporary_path.replace(path)
