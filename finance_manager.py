import json
import os
from transaction import Transaction


class FinanceManager:
    """
    Manages all financial transactions.
    This class is responsible for adding, deleting, saving, loading,
    and calculating statistics.
    """

    def __init__(self, file_path="data/transactions.json"):
        self.file_path = file_path
        self.transactions = []
        self.load_transactions()

    def load_transactions(self):
        """
        Loads transactions from a JSON file.
        If the file does not exist, it creates an empty data file.
        """
        try:
            if not os.path.exists(self.file_path):
                os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
                self.save_transactions()
                return

            with open(self.file_path, "r", encoding="utf-8") as file:
                data = json.load(file)
                self.transactions = [Transaction.from_dict(item) for item in data]

        except json.JSONDecodeError:
            print("Warning: Data file is damaged or empty. Starting with an empty list.")
            self.transactions = []

        except FileNotFoundError:
            print("Warning: Data file was not found. Starting with an empty list.")
            self.transactions = []

    def save_transactions(self):
        """
        Saves all transactions to a JSON file.
        """
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(
                [transaction.to_dict() for transaction in self.transactions],
                file,
                indent=4
            )

    def add_transaction(self, transaction):
        """
        Adds a new transaction and saves it to the file.
        """
        self.transactions.append(transaction)
        self.save_transactions()

    def delete_transaction(self, transaction_id):
        """
        Deletes a transaction by its number in the list.
        Returns True if deletion was successful.
        """
        if transaction_id < 1 or transaction_id > len(self.transactions):
            return False

        self.transactions.pop(transaction_id - 1)
        self.save_transactions()
        return True

    def get_all_transactions(self):
        """
        Returns all transactions.
        """
        return self.transactions

    def get_balance_summary(self):
        """
        Calculates total income, total expenses, and current balance.
        """
        total_income = 0
        total_expenses = 0

        for transaction in self.transactions:
            if transaction.transaction_type == "income":
                total_income += transaction.amount
            elif transaction.transaction_type == "expense":
                total_expenses += transaction.amount

        balance = total_income - total_expenses

        return {
            "total_income": total_income,
            "total_expenses": total_expenses,
            "balance": balance
        }

    def get_category_statistics(self):
        """
        Calculates income and expense statistics by category.
        Uses dictionaries to group amounts by category.
        """
        statistics = {
            "income": {},
            "expense": {}
        }

        for transaction in self.transactions:
            transaction_type = transaction.transaction_type
            category = transaction.category

            if category not in statistics[transaction_type]:
                statistics[transaction_type][category] = 0

            statistics[transaction_type][category] += transaction.amount

        return statistics
