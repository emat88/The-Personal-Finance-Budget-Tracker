# Freelancer Budget Tracker

A command-line Python app for tracking income and expenses, with live currency conversion.

## Features
- Log income or expense transactions (amount, category, type, date)
- View all transactions, optionally filtered by category
- Calculate net balance (total income minus total expenses)
- Convert the balance to any currency using live rates from [open.er-api.com](https://open.er-api.com/v6/latest/USD)
- Records are saved to `transactions.json` between runs

## Project structure
| File | Purpose |
|---|---|
| `transaction.py` | `Transaction` class and fixed `CATEGORIES` tuple |
| `budget_manager.py` | `BudgetManager` class: list storage, totals, sets, JSON save/load |
| `currency_api.py` | API request and JSON parsing with error handling |
| `main.py` | `while True` interactive menu and input validation |

## Setup
```bash
pip3 install -r requirements.txt
python3 main.py
```

## Concepts used
- **OOP:** `Transaction` and `BudgetManager` classes with `__init__`
- **Lists:** transactions stored in a list of objects
- **Tuples:** immutable `CATEGORIES` and `TRANSACTION_TYPES`
- **Sets:** unique categories and dates for summaries
- **Dictionaries:** JSON parsing and category summaries
- **Error handling:** `try/except` for numeric input, file I/O, and network errors
