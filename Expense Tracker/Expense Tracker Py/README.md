# Expense Tracker

A command-line expense tracking application written in Python. It allows users to record expenses, review spending, view totals by category, and delete entries.

## Features

- Add expenses with amount, category, description and date
- Use today's date or enter a date manually
- View all saved expenses
- View total spending, number of expenses and average expense
- Summarise spending by category
- Delete an expense by its ID
- Persist data in a local JSON file

## Requirements

- Python 3.9 or later
- No third-party packages required

## Run

```bash
python main.py
```

The application creates `expenses.json` when an expense is first saved. This local data file is intentionally excluded from Git.

## Project structure

- `main.py` — command-line interface and application flow
- `models.py` — expense data creation
- `expense_manager.py` — expense operations and calculations
- `storage.py` — JSON loading and saving

## Notes

This is a local command-line learning project. The JSON file is not encrypted and should not be used to store sensitive financial information.
