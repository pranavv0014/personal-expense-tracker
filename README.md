# Personal Expense Tracker

A Python command-line application for recording and reviewing expenses. This project demonstrates object-oriented programming, modular Python code, validation and local JSON persistence.

## Features

- Add expenses with an amount, category and description.
- View saved expenses and calculate total spending.
- Summarize expenses by category and search by category (case-insensitive).
- Delete an expense by ID.
- Save and reload records from a local JSON file.

## Getting started

**Requirements:** Python 3; no third-party packages are required.

```bash
git clone https://github.com/pranavv0014/personal-expense-tracker.git
cd personal-expense-tracker
python main.py
```

Choose an option from the terminal menu. For example, add an expense with a positive amount and a category, then view the category summary. The application writes to `expenses.json` in the current working directory.

## Project structure

| File | Responsibility |
| --- | --- |
| `main.py` | Menu, input handling and command routing |
| `expense.py` | Expense model, timestamps, serialization |
| `expense_manager.py` | CRUD operations, search, totals and summaries |
| `storage.py` | JSON file loading and saving |
| `expenses.json` | Example data / local storage |

## What this demonstrates

- Separation of data models, storage and business logic.
- Working with JSON, lists, dictionaries and Python classes.
- Basic input validation and exception handling for numeric inputs.

## Limitations and next steps

This is a learning project, not a production financial application. It uses floating-point amounts and local JSON storage. Future improvements include decimal-based currency handling, robust malformed-file recovery, automated tests and export functionality. Use synthetic data when testing; avoid committing private financial information.

[More projects and security learning](https://github.com/pranavv0014)
