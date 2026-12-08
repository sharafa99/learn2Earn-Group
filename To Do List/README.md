# CLI To-Do List

A command-line task management application built with Python. Tasks are stored locally in JSON.

## Features

- Create tasks with title, priority and optional due date
- View all tasks and their completion status
- Mark tasks as completed
- Edit task details
- Delete tasks with confirmation
- Filter tasks by status and priority
- Persist tasks between runs using JSON

## Requirements

- Python 3.9 or later
- No third-party packages required

## Run

```bash
python main.py
```

The application creates `tasks.json` when tasks are saved. This generated data file is excluded from Git.

## Project structure

- `main.py` — menu, input and display logic
- `models.py` — task data creation
- `task_manager.py` — task operations and filtering
- `storage.py` — JSON persistence
