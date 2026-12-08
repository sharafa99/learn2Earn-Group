def create_task(date_created, title, priority, due_date):
    return {
        "Date Created": date_created,
        "Title": title,
        "Priority": priority,
        "Due Date": due_date,
        "Completed": False
    }
