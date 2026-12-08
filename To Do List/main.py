import os
import datetime
import storage
import models
import task_manager


def header(text):
    print("=" * 55)
    print(text.center(55))
    print("=" * 55)


def clear_terminal():
    os.system("cls" if os.name == "nt" else "clear")


def today_date():
    return datetime.date.today().isoformat()


def due_date_generator():
    while True:
        date_text = input("Due date (YYYY-MM-DD): ").strip()
        try:
            return datetime.date.fromisoformat(date_text).isoformat()
        except ValueError:
            print("Enter a valid date in YYYY-MM-DD format.")


def get_priority():
    while True:
        priority = input("Priority (Low/Medium/High): ").strip().capitalize()
        if priority in ("Low", "Medium", "High"):
            return priority
        print("Choose Low, Medium or High.")


def display_task(task):
    print(f"Created: {task['Date Created']} | Title: {task['Title']} | "
          f"Priority: {task['Priority']} | Due: {task['Due Date'] or 'N/A'} | "
          f"Completed: {'Yes' if task['Completed'] else 'No'}")


def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    print(f"{'ID':<6} {'CREATED':<12} {'PRIORITY':<10} {'STATUS':<12} {'DUE DATE':<12} TITLE")
    print("-" * 85)
    for task_id, task in tasks.items():
        status = "Completed" if task["Completed"] else "Pending"
        print(f"{task_id:<6} {task['Date Created']:<12} {task['Priority']:<10} "
              f"{status:<12} {(task['Due Date'] or 'N/A'):<12} {task['Title']}")


def pause():
    input("\nPress Enter to return to the menu...")


def main():
    tasks = storage.load_storage("tasks.json")
    while True:
        clear_terminal()
        header("CLI TO-DO LIST")
        print("1. Add task\n2. View tasks\n3. Mark task as completed\n4. Edit task\n5. Delete task\n6. Filter tasks\n7. Exit")
        choice = input("\nChoose an option (1-7): ").strip()

        if choice == "1":
            title = input("Task title: ").strip()
            if not title:
                print("Title cannot be empty.")
                pause()
                continue
            priority = get_priority()
            due_choice = input("Add a due date? (y/n): ").strip().lower()
            due_date = due_date_generator() if due_choice == "y" else None
            task = models.create_task(today_date(), title, priority, due_date)
            display_task(task)
            if input("Save task? (y/n): ").strip().lower() == "y":
                tasks = task_manager.add_task(task, tasks)
                storage.save_task(tasks, "tasks.json")
                print("Task saved.")
            else:
                print("Task not saved.")
            pause()

        elif choice == "2":
            view_tasks(tasks)
            pause()

        elif choice == "3":
            view_tasks(tasks)
            task_id = input("Task ID to mark completed: ").strip()
            tasks, updated = task_manager.mark_task(task_id, tasks)
            if updated:
                storage.save_task(tasks, "tasks.json")
                print("Task marked as completed.")
            else:
                print("Task ID not found or task is already completed.")
            pause()

        elif choice == "4":
            view_tasks(tasks)
            task_id = input("Task ID to edit: ").strip()
            if task_id not in tasks:
                print("Task ID not found.")
                pause()
                continue
            current = tasks[task_id]
            title = input(f"Title [{current['Title']}]: ").strip() or None
            priority_input = input(f"Priority [{current['Priority']}] (blank to keep): ").strip()
            priority = priority_input.capitalize() if priority_input else None
            if priority is not None and priority not in ("Low", "Medium", "High"):
                print("Invalid priority; no changes made.")
                pause()
                continue
            due_input = input(f"Due date [{current['Due Date'] or 'N/A'}] (blank to keep, '-' to clear): ").strip()
            if due_input == "-":
                due_date = None
                # edit_task uses None to mean unchanged; clear directly below.
            elif due_input:
                try:
                    due_date = datetime.date.fromisoformat(due_input).isoformat()
                except ValueError:
                    print("Invalid date; no changes made.")
                    pause()
                    continue
            else:
                due_date = None
            tasks, updated = task_manager.edit_task(task_id, tasks, title, priority, due_date)
            if due_input == "-":
                tasks[task_id]["Due Date"] = None
            storage.save_task(tasks, "tasks.json")
            print("Task updated.")
            pause()

        elif choice == "5":
            view_tasks(tasks)
            task_id = input("Task ID to delete: ").strip()
            if task_id not in tasks:
                print("Task ID not found.")
            elif input(f"Delete task {task_id}? (y/n): ").strip().lower() == "y":
                tasks, _, _ = task_manager.delete_task(tasks, task_id)
                storage.save_task(tasks, "tasks.json")
                print("Task deleted.")
            else:
                print("Deletion cancelled.")
            pause()

        elif choice == "6":
            status = input("Status (all/pending/completed): ").strip().lower()
            if status not in ("all", "pending", "completed"):
                print("Invalid status.")
            else:
                priority_input = input("Priority filter (Low/Medium/High or blank): ").strip()
                priority = priority_input.capitalize() if priority_input else None
                filtered = task_manager.filter_tasks(tasks, status, priority)
                view_tasks(filtered)
            pause()

        elif choice == "7":
            print("Goodbye! Stay organised.")
            break
        else:
            print("Please choose an option from 1 to 7.")
            pause()


if __name__ == "__main__":
    main()
