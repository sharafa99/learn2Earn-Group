def id_generator(expenses):
    if not expenses:
        return 1
    return max(int(key) for key in expenses) + 1


def add_expense(new_expense, expenses):
    modified_expenses = expenses.copy()
    modified_expenses[str(id_generator(expenses))] = new_expense
    return modified_expenses


def calculate_total(expenses):
    return round(sum(item["Amount"] for item in expenses.values()), 2)


def calculate_number_of_expenses(expenses):
    return len(expenses)


def calculate_average(total_expenses, len_expenses):
    return round(total_expenses / len_expenses, 2) if len_expenses else 0


def build_spending_summary(expenses):
    total = calculate_total(expenses)
    count = calculate_number_of_expenses(expenses)
    return {
        "Total spending": total,
        "Number of expenses": count,
        "Average expense": calculate_average(total, count)
    }


def calculate_category_totals(expenses):
    category_totals = {}
    for item in expenses.values():
        category = item["Category"]
        category_totals[category] = category_totals.get(category, 0) + item["Amount"]
    return category_totals


def delete_expense(expenses, expense_id):
    modified_expenses = expenses.copy()
    deleted = modified_expenses.pop(str(expense_id), None)
    return modified_expenses, deleted
