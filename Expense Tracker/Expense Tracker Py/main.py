import os
import time
import math
import datetime
import storage
import expense_manager
import models


def header(text):
    space = max(0, (50 - len(text)) // 2)
    print("=" * 50)
    print(" " * space + text)
    print("=" * 50)


def clear_terminal():
    os.system("cls" if os.name == "nt" else "clear")


def get_amount():
    while True:
        try:
            amount = float(input("Insert your expense amount here: ").strip())
            if not math.isfinite(amount) or amount <= 0:
                raise ValueError
            return round(amount, 2)
        except ValueError:
            print("Enter a valid positive amount.")


def get_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def date_generator():
    while True:
        option = input("1. Use today's date\n2. Enter date manually\nSelect 1 or 2: ").strip()
        if option == "1":
            return datetime.date.today().isoformat()
        if option == "2":
            date_text = input("Enter date (YYYY-MM-DD): ").strip()
            try:
                return datetime.date.fromisoformat(date_text).isoformat()
            except ValueError:
                print("Enter a valid date in YYYY-MM-DD format.")
        else:
            print("Please choose 1 or 2.")


def display_expense(item):
    print("\nDate: {Date}\nAmount: ₦{Amount:.2f}\nCategory: {Category}\nDescription: {Description}".format(**item))


def view_expense(expenses):
    if not expenses:
        print("No expenses found.")
        return
    print(f"{'ID':<6} {'DATE':<12} {'AMOUNT':<14} {'CATEGORY':<18} DESCRIPTION")
    print("-" * 85)
    for key, item in expenses.items():
        print(f"{key:<6} {item['Date']:<12} ₦{item['Amount']:<13.2f} {item['Category']:<18} {item['Description']}")


def pause():
    input("\nPress Enter to return to the menu...")


def main():
    expenses = storage.load_storage("expenses.json")
    while True:
        clear_terminal()
        header("Expense Tracker")
        print("1. Add expense\n2. View expenses\n3. View spending summary\n4. View category summary\n5. Delete expense\n6. Exit")
        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            clear_terminal()
            header("Add Expense")
            amount = get_amount()
            category = get_text("Category: ")
            description = get_text("Short description: ")
            expense_date = date_generator()
            new_expense = models.expense(amount, category, description, expense_date)
            display_expense(new_expense)
            if input("Save this expense? (yes/no): ").strip().lower() in ("yes", "y"):
                expenses = expense_manager.add_expense(new_expense, expenses)
                storage.save_expense(expenses, "expenses.json")
                print("Expense saved successfully.")
            else:
                print("Expense was not saved.")
            pause()

        elif choice == "2":
            clear_terminal()
            header("View Expenses")
            view_expense(expenses)
            pause()

        elif choice == "3":
            clear_terminal()
            header("Spending Summary")
            summary = expense_manager.build_spending_summary(expenses)
            print(f"Total spending: ₦{summary['Total spending']:.2f}")
            print(f"Number of expenses: {summary['Number of expenses']}")
            print(f"Average expense: ₦{summary['Average expense']:.2f}")
            pause()

        elif choice == "4":
            clear_terminal()
            header("Category Summary")
            totals = expense_manager.calculate_category_totals(expenses)
            if not totals:
                print("No expenses found.")
            for category, total in totals.items():
                print(f"{category}: ₦{total:.2f}")
            pause()

        elif choice == "5":
            clear_terminal()
            header("Delete Expense")
            view_expense(expenses)
            expense_id = input("\nEnter expense ID: ").strip()
            if expense_id not in expenses:
                print("Expense ID not found.")
            elif input(f"Permanently delete expense {expense_id}? (y/n): ").strip().lower() == "y":
                expenses, deleted = expense_manager.delete_expense(expenses, expense_id)
                storage.save_expense(expenses, "expenses.json")
                print("Expense deleted.")
            else:
                print("Deletion cancelled.")
            pause()

        elif choice == "6":
            print("Goodbye.")
            break
        else:
            print("Please choose an option from 1 to 6.")
            time.sleep(1)


if __name__ == "__main__":
    main()
