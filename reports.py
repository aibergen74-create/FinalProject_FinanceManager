import csv
import json
import os


def export_to_csv(transactions, file_path="reports/finance_report.csv"):
    """
    Exports all transactions to a CSV file.
    CSV files can be opened in Excel or Google Sheets.
    """
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        fieldnames = ["date", "type", "amount", "category", "description"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for transaction in transactions:
            writer.writerow(transaction.to_dict())

    return file_path


def export_to_json(
    transactions,
    balance_summary,
    category_statistics,
    file_path="reports/finance_report.json"
):
    """
    Exports a full financial report to a JSON file.
    The report includes all transactions, balance summary,
    and category statistics.
    """
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    report_data = {
        "balance_summary": balance_summary,
        "category_statistics": category_statistics,
        "transactions": [
            transaction.to_dict() for transaction in transactions
        ]
    }

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(report_data, file, indent=4)

    return file_path


def print_report_message(file_path):
    """
    Prints a simple success message after report export.
    """
    print(f"Report was successfully saved to: {file_path}")
