from datetime import datetime
from transaction import Transaction
from finance_manager import FinanceManager
from reports import export_to_csv, export_to_json, print_report_message


def pause():
    """
    Pauses the program until the user presses Enter.
    """
    input("\nPress Enter to continue...")


def get_valid_date():
    """
    Gets a valid date from the user.
    If the user presses Enter, today's date is used.
    """
    while True:
        date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()

        if date_input == "":
            return datetime.today().strftime("%Y-%m-%d")

        try:
            datetime.strptime(date_input, "%Y-%m-%d")
            return date_input
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")


def get_valid_transaction_type():
    """
    Gets a valid transaction type from the user.
    Only 'income' and 'expense' are allowed.
    """
    while True:
        transaction_type = input("Enter type (income/expense): ").strip().lower()

        if transaction_type in ["income", "expense"]:
            return transaction_type

        print("Invalid type. Please enter 'income' or 'expense'.")


def get_valid_amount():
    """
    Gets a valid positive amount from the user.
    """
    while True:
        amount_input = input("Enter amount: ").strip()

        try:
            amount = float(amount_input)

            if amount <= 0:
                print("Amount must be greater than 0.")
            else:
                return amount

        except ValueError:
            print("Invalid amount. Please enter a number.")


def get_not_empty_text(prompt):
    """
    Gets a non-empty text value from the user.
    Used for category and description.
    """
    while True:
        text = input(prompt).strip()

        if text:
            return text

        print("This field cannot be empty.")

def choose_category(transaction_type):
    """
    Allows the user to choose a category from a predefined list.
    The user can also enter a custom category.
    """
    income_categories = ["Salary", "Gift", "Investment", "Business", "Other"]
    expense_categories = ["Food", "Transport", "Entertainment", "Health", "Education", "Bills", "Shopping", "Other"]

    if transaction_type == "income":
        categories = income_categories
    else:
        categories = expense_categories

    print("\nAvailable categories:")

    for index, category in enumerate(categories, start=1):
        print(f"{index}. {category}")

    print(f"{len(categories) + 1}. Custom category")

    while True:
        choice = input("Choose category number: ").strip()

        try:
            choice_number = int(choice)

            if 1 <= choice_number <= len(categories):
                return categories[choice_number - 1]

            if choice_number == len(categories) + 1:
                return get_not_empty_text("Enter custom category: ")

            print("Invalid category number.")

        except ValueError:
            print("Invalid input. Please enter a number.")


def add_transaction(manager):
    """
    Adds a new income or expense transaction.
    """
    print("\n--- Add Transaction ---")

    date = get_valid_date()
    transaction_type = get_valid_transaction_type()
    amount = get_valid_amount()
    category = choose_category(transaction_type)
    description = get_not_empty_text("Enter description: ")

    transaction = Transaction(
        date,
        transaction_type,
        amount,
        category,
        description
    )

    manager.add_transaction(transaction)
    print("Transaction added successfully.")


def view_all_transactions(manager):
    """
    Shows all saved transactions.
    """
    print("\n--- All Transactions ---")

    transactions = manager.get_all_transactions()

    if not transactions:
        print("No transactions found.")
        return

    for index, transaction in enumerate(transactions, start=1):
        print(f"{index}. {transaction}")

def filter_transactions(manager):
    """
    Filters transactions by type or category.
    """
    print("\n--- Filter Transactions ---")
    print("1. Filter by type")
    print("2. Filter by category")

    choice = input("Choose filter option: ").strip()
    transactions = manager.get_all_transactions()

    if not transactions:
        print("No transactions found.")
        return

    filtered_transactions = []

    if choice == "1":
        transaction_type = get_valid_transaction_type()

        for transaction in transactions:
            if transaction.transaction_type == transaction_type:
                filtered_transactions.append(transaction)

    elif choice == "2":
        category = get_not_empty_text("Enter category: ").lower()

        for transaction in transactions:
            if transaction.category.lower() == category:
                filtered_transactions.append(transaction)

    else:
        print("Invalid filter option.")
        return

    if not filtered_transactions:
        print("No matching transactions found.")
        return

    print("\nFiltered transactions:")

    for index, transaction in enumerate(filtered_transactions, start=1):
        print(f"{index}. {transaction}")


def view_balance_summary(manager):
    """
    Shows total income, total expenses, and balance.
    """
    print("\n--- Balance Summary ---")

    summary = manager.get_balance_summary()

    print(f"Total income:   {summary['total_income']:.2f}")
    print(f"Total expenses: {summary['total_expenses']:.2f}")
    print(f"Balance:        {summary['balance']:.2f}")

def view_monthly_summary(manager):
    """
    Shows total income, total expenses, and balance for a selected month.
    Month format must be YYYY-MM.
    """
    print("\n--- Monthly Summary ---")

    month_input = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month_input, "%Y-%m")
    except ValueError:
        print("Invalid month format. Please use YYYY-MM.")
        return

    total_income = 0
    total_expenses = 0

    for transaction in manager.get_all_transactions():
        if transaction.date.startswith(month_input):
            if transaction.transaction_type == "income":
                total_income += transaction.amount
            elif transaction.transaction_type == "expense":
                total_expenses += transaction.amount

    balance = total_income - total_expenses

    print(f"\nSummary for {month_input}:")
    print(f"Total income:   {total_income:.2f}")
    print(f"Total expenses: {total_expenses:.2f}")
    print(f"Balance:        {balance:.2f}")


def view_category_statistics(manager):
    """
    Shows income and expense statistics grouped by category.
    """
    print("\n--- Category Statistics ---")

    statistics = manager.get_category_statistics()

    print("\nIncome by category:")
    if statistics["income"]:
        for category, amount in statistics["income"].items():
            print(f"{category}: {amount:.2f}")
    else:
        print("No income data.")

    print("\nExpenses by category:")
    if statistics["expense"]:
        for category, amount in statistics["expense"].items():
            print(f"{category}: {amount:.2f}")
    else:
        print("No expense data.")


def delete_transaction(manager):
    """
    Deletes a transaction by ID.
    """
    print("\n--- Delete Transaction ---")

    transactions = manager.get_all_transactions()

    if not transactions:
        print("No transactions to delete.")
        return

    view_all_transactions(manager)

    try:
        transaction_id = int(input("\nEnter transaction number to delete: "))

        if manager.delete_transaction(transaction_id):
            print("Transaction deleted successfully.")
        else:
            print("Invalid transaction number.")

    except ValueError:
        print("Invalid input. Please enter a number.")


def export_csv_report(manager):
    """
    Exports all transactions to a CSV report.
    """
    transactions = manager.get_all_transactions()

    if not transactions:
        print("No transactions to export.")
        return

    file_path = export_to_csv(transactions)
    print_report_message(file_path)


def export_json_report(manager):
    """
    Exports full report to a JSON file.
    """
    transactions = manager.get_all_transactions()

    if not transactions:
        print("No transactions to export.")
        return

    balance_summary = manager.get_balance_summary()
    category_statistics = manager.get_category_statistics()

    file_path = export_to_json(
        transactions,
        balance_summary,
        category_statistics
    )

    print_report_message(file_path)


def show_menu():
    """
    Displays the main menu.
    """
    print("\n========== Personal Finance Manager ==========")
    print("1. Add transaction")
    print("2. View all transactions")
    print("3. View balance summary")
    print("4. View category statistics")
    print("5. Filter transactions")
    print("6. View monthly summary")
    print("7. Export CSV report")
    print("8. Export JSON report")
    print("9. Delete transaction")
    print("10. Exit")
    print("==============================================")


def main():
    """
    Main function of the program.
    """
    manager = FinanceManager()

    while True:
        show_menu()

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_transaction(manager)
            pause()

        elif choice == "2":
            view_all_transactions(manager)
            pause()

        elif choice == "3":
            view_balance_summary(manager)
            pause()

        elif choice == "4":
            view_category_statistics(manager)
            pause()

        elif choice == "5":
            export_csv_report(manager)
            pause()

        elif choice == "6":
            export_json_report(manager)
            pause()

        elif choice == "7":
            delete_transaction(manager)
            pause()

        elif choice == "8":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose a number from 1 to 8.")
            pause()


if __name__ == "__main__":
    main()
