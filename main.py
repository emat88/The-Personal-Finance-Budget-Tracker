"""
main.py
Command-line Freelancer Budget Tracker.
Run with:  python3 main.py
"""

from budget_manager import BudgetManager
from currency_api import convert_amount, fetch_exchange_rates
from transaction import CATEGORIES, TRANSACTION_TYPES, Transaction
from datetime import datetime


# ---------- Input helper functions ----------

def get_positive_amount(prompt):
    """Keep asking until the user enters a positive number."""
    while True:
        raw = input(prompt).strip().replace("$", "").replace(",", "")
        try:
            amount = float(raw)
            if amount > 0:
                return amount
            print("Amount must be greater than zero.")
        except ValueError:
            print("Invalid number. Please enter a numeric amount (e.g. 45.50).")


def choose_from_tuple(prompt, options):
    """Show a numbered list from a tuple and return the user's choice."""
    for index, option in enumerate(options, start=1):
        print(f"  {index}. {option.title()}")
    while True:
        raw = input(prompt).strip()
        if raw.isdigit() and 1 <= int(raw) <= len(options):
            return options[int(raw) - 1]
        print(f"Please enter a number from 1 to {len(options)}.")


def get_date(prompt):
    """Ask for a date in YYYY-MM-DD format; blank input means today."""
    while True:
        raw = input(prompt).strip()
        if raw == "":
            return None                       # Transaction defaults to today
        try:
            datetime.strptime(raw, "%Y-%m-%d")
            return raw
        except ValueError:
            print("Invalid date. Use the format YYYY-MM-DD.")


# ---------- Menu actions ----------

def log_transaction(manager):
    """Menu option 1: create and store a new transaction."""
    print("\nTransaction type:")
    transaction_type = choose_from_tuple("Choose type: ", TRANSACTION_TYPES)
    print("\nCategory:")
    category = choose_from_tuple("Choose category: ", CATEGORIES)
    amount = get_positive_amount("Amount: $")
    transaction_date = get_date("Date (YYYY-MM-DD, blank for today): ")

    try:
        transaction = Transaction(amount, category, transaction_type,
                                  transaction_date)
        manager.add_transaction(transaction)
        print(f"Saved: {transaction}")
    except ValueError as error:
        print(f"Could not save transaction: {error}")


def view_transactions(manager):
    """Menu option 2: list transactions, with an optional category filter."""
    if not manager.transactions:
        print("\nNo transactions recorded yet.")
        return

    filter_choice = input("\nFilter by category? (y/n): ").strip().lower()
    category = None
    if filter_choice == "y":
        category = choose_from_tuple("Choose category: ", CATEGORIES)

    results = manager.get_transactions(category=category)
    if not results:
        print(f"No transactions found for {category}.")
        return

    print("\nDate       | Type    | Category      | Amount")
    print("-" * 50)
    for transaction in results:
        print(transaction)

    # Set-based summary: each category appears only once
    print("\nNet by category:")
    for cat, total in manager.category_summary().items():
        sign = "-" if total < 0 else ""
        print(f"  {cat:<13} {sign}${abs(total):,.2f}")
    print(f"Days with activity: {len(manager.unique_dates())}")


def show_balance(manager):
    """Menu option 3: show income, expenses, and net balance."""
    print(f"\nTotal income:   ${manager.total_income():,.2f}")
    print(f"Total expenses: ${manager.total_expenses():,.2f}")
    print(f"Net balance:    ${manager.net_balance():,.2f}")


def convert_balance(manager):
    """Menu option 4: fetch live rates and convert the net balance."""
    print("\nFetching live exchange rates...")
    rates = fetch_exchange_rates("USD")
    if rates is None:
        return

    balance = manager.net_balance()
    target = input("Enter a currency code (e.g. EUR, JPY, DOP): ").strip().upper()
    if not target.isalpha() or len(target) != 3:
        print("Currency codes are 3 letters, e.g. EUR.")
        return

    converted = convert_amount(balance, target, rates)
    if converted is None:
        print(f"Currency '{target}' was not found in the API response.")
        return

    print(f"Rate: 1 USD = {rates[target]} {target}")
    print(f"${balance:,.2f} USD = {converted:,.2f} {target}")


# ---------- Main loop ----------

def main():
    """Run the interactive menu until the user chooses to exit."""
    manager = BudgetManager()

    while True:
        print("\n===== Freelancer Budget Tracker =====")
        print("1. Log a new transaction")
        print("2. View all transactions")
        print("3. Show net balance")
        print("4. Convert balance to another currency")
        print("5. Exit")
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            log_transaction(manager)
        elif choice == "2":
            view_transactions(manager)
        elif choice == "3":
            show_balance(manager)
        elif choice == "4":
            convert_balance(manager)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nExiting. Goodbye!")
