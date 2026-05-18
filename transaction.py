class Transaction:
    """
    Represents one financial transaction.
    A transaction can be income or expense.
    """

    def __init__(self, date, transaction_type, amount, category, description):
        self.date = date
        self.transaction_type = transaction_type
        self.amount = amount
        self.category = category
        self.description = description

    def to_dict(self):
        """
        Converts transaction object to dictionary.
        This is needed for saving data to JSON and CSV.
        """
        return {
            "date": self.date,
            "type": self.transaction_type,
            "amount": self.amount,
            "category": self.category,
            "description": self.description
        }

    @staticmethod
    def from_dict(data):
        """
        Creates a Transaction object from dictionary data.
        This is needed when loading data from JSON file.
        """
        return Transaction(
            data["date"],
            data["type"],
            float(data["amount"]),
            data["category"],
            data.get("description", "")
        )

    def __str__(self):
        return f"{self.date} | {self.transaction_type} | {self.amount:.2f} | {self.category} | {self.description}"
