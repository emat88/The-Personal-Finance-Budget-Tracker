"""
transaction.py
Defines the Transaction class and the fixed category/type tuples.
"""

from datetime import date

# Immutable tuples: categories and types cannot be changed at runtime
CATEGORIES = ("Food", "Rent", "Freelance", "Utilities", "Entertainment")
TRANSACTION_TYPES = ("income", "expense")


class Transaction:
    """Represents a single income or expense record."""

    def __init__(self, amount, category, transaction_type, transaction_date=None):
        """
        Create a new transaction.

        amount           -- positive number (float)
        category         -- one of CATEGORIES
        transaction_type -- "income" or "expense"
        transaction_date -- "YYYY-MM-DD" string; defaults to today
        """
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        if category not in CATEGORIES:
            raise ValueError(f"Category must be one of {CATEGORIES}.")
        if transaction_type not in TRANSACTION_TYPES:
            raise ValueError("Type must be 'income' or 'expense'.")

        self.amount = round(float(amount), 2)
        self.category = category
        self.transaction_type = transaction_type
        self.transaction_date = transaction_date or date.today().isoformat()

    def to_dict(self):
        """Return the transaction as a dictionary (used for saving to JSON)."""
        return {
            "amount": self.amount,
            "category": self.category,
            "type": self.transaction_type,
            "date": self.transaction_date,
        }

    @classmethod
    def from_dict(cls, data):
        """Rebuild a Transaction object from a dictionary."""
        return cls(data["amount"], data["category"], data["type"], data["date"])

    def __str__(self):
        """Readable one-line version for printing in the menu."""
        sign = "+" if self.transaction_type == "income" else "-"
        return (f"{self.transaction_date} | {self.transaction_type.title():<7} | "
                f"{self.category:<13} | {sign}${self.amount:,.2f}")
