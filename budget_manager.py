"""
budget_manager.py
Defines the BudgetManager class, which holds and manages all transactions.
"""

import json
import os

from transaction import Transaction


class BudgetManager:
    """Stores a list of Transaction objects and performs calculations on them."""

    def __init__(self, data_file="transactions.json"):
        """Start with an empty list, then load any saved records from disk."""
        self.transactions = []          # list of Transaction objects
        self.data_file = data_file
        self.load_transactions()

    def add_transaction(self, transaction):
        """Add a Transaction object to the list and save to disk."""
        self.transactions.append(transaction)
        self.save_transactions()

    def get_transactions(self, category=None, transaction_type=None):
        """Return all transactions, optionally filtered by category and/or type."""
        results = self.transactions
        if category:
            results = [t for t in results if t.category == category]
        if transaction_type:
            results = [t for t in results if t.transaction_type == transaction_type]
        return results

    def total_income(self):
        """Sum of all income transactions."""
        return sum(t.amount for t in self.transactions
                   if t.transaction_type == "income")

    def total_expenses(self):
        """Sum of all expense transactions."""
        return sum(t.amount for t in self.transactions
                   if t.transaction_type == "expense")

    def net_balance(self):
        """Total income minus total expenses."""
        return round(self.total_income() - self.total_expenses(), 2)

    def unique_categories(self):
        """Set of categories that have activity (no duplicates)."""
        return {t.category for t in self.transactions}

    def unique_dates(self):
        """Set of dates on which activity occurred (no duplicates)."""
        return {t.transaction_date for t in self.transactions}

    def category_summary(self):
        """Dictionary of category -> net total, built from the unique category set."""
        summary = {}
        for category in sorted(self.unique_categories()):
            total = 0.0
            for t in self.get_transactions(category=category):
                total += t.amount if t.transaction_type == "income" else -t.amount
            summary[category] = round(total, 2)
        return summary

    def save_transactions(self):
        """Write all transactions to a JSON file as a list of dictionaries."""
        try:
            with open(self.data_file, "w") as file:
                json.dump([t.to_dict() for t in self.transactions], file, indent=4)
        except OSError as error:
            print(f"Warning: could not save transactions ({error}).")

    def load_transactions(self):
        """Load transactions from the JSON file if it exists and is valid."""
        if not os.path.exists(self.data_file):
            return
        try:
            with open(self.data_file, "r") as file:
                records = json.load(file)
            self.transactions = [Transaction.from_dict(r) for r in records]
        except (OSError, json.JSONDecodeError, KeyError, ValueError) as error:
            print(f"Warning: saved data could not be loaded ({error}). "
                  "Starting with an empty list.")
            self.transactions = []
