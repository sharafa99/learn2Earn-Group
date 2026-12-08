def id_generator(tasks):
    return max((int(key) for key in tasks), default=0) + 1


def add_task(new_task, tasks):
    modified_tasks = tasks.copy()
    modified_tasks[str(id_generator(tasks))] = new_task
    return modified_tasks


def delete_task(tasks, task_id):
    modified_tasks = tasks.copy()
    deleted_task = modified_tasks.pop(str(task_id), None)
    return modified_tasks, deleted_task, deleted_task is not None


def mark_task(task_id, tasks):
    task_id = str(task_id)
    if task_id not in tasks or tasks[task_id]["Completed"]:
        return tasks.copy(), False
    modified_tasks = tasks.copy()
    modified_tasks[task_id] = tasks[task_id].copy()
    modified_tasks[task_id]["Completed"] = True
    return modified_tasks, True


def edit_task(task_id, tasks, title=None, priority=None, due_date=None):
    task_id = str(task_id)
    if task_id not in tasks:
        return tasks.copy(), False
    modified_tasks = tasks.copy()
    modified_tasks[task_id] = tasks[task_id].copy()
    if title is not None:
        modified_tasks[task_id]["Title"] = title
    if priority is not None:
        modified_tasks[task_id]["Priority"] = priority
    if due_date is not None:
        modified_tasks[task_id]["Due Date"] = due_date
    return modified_tasks, True


def filter_tasks(tasks, status="all", priority=None):
    result = {}
    for task_id, task in tasks.items():
        status_match = status == "all" or (status == "completed" and task["Completed"]) or (status == "pending" and not task["Completed"])
        priority_match = priority is None or task["Priority"].casefold() == priority.casefold()
        if status_match and priority_match:
            result[task_id] = task
    return result
