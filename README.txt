Personal Finance Manager

Description:
Personal Finance Manager is a Python console application for managing personal finances.
The program allows users to add income and expense transactions, select categories,
view all records, calculate balance, analyze category statistics, filter transactions,
view monthly summaries, and export financial reports in CSV and JSON formats.

Project Goal:
The goal of this project is to create a simple and useful finance management tool
that helps users track their income and expenses and understand their spending habits.

Main Features:
1. Add income and expense transactions.
2. Select categories from predefined category lists.
3. Use custom categories if needed.
4. View all saved transactions.
5. Calculate total income, total expenses, and current balance.
6. Show category statistics for income and expenses.
7. Filter transactions by type or category.
8. View monthly financial summary.
9. Export transactions to a CSV report.
10. Export a full financial report to a JSON file.
11. Delete transactions.
12. Save and load data using a JSON file.

Application Menu:
1. Add transaction
2. View all transactions
3. View balance summary
4. View category statistics
5. Filter transactions
6. View monthly summary
7. Export CSV report
8. Export JSON report
9. Delete transaction
10. Exit

Project Files:
main.py
- Contains the main menu and user interface.
- Handles user input and connects all parts of the program.

transaction.py
- Contains the Transaction class.
- Represents one financial transaction.

finance_manager.py
- Contains the FinanceManager class.
- Manages all transactions.
- Saves and loads data.
- Calculates balance and category statistics.

reports.py
- Contains functions for exporting reports.
- Creates CSV and JSON report files.

data/transactions.json
- Stores saved transaction data.

reports/finance_report.csv
- Generated CSV report with all transactions.

reports/finance_report.json
- Generated JSON report with balance summary, category statistics, and all transactions.

How to Run:
1. Open the project folder in Visual Studio Code.
2. Open main.py.
3. Click Run Python File.
4. You can also run the project from the terminal using:
   python main.py

How to Add a Transaction:
1. Choose option 1 from the menu.
2. Enter a date in YYYY-MM-DD format or press Enter to use today's date.
3. Enter transaction type: income or expense.
4. Enter the amount.
5. Choose a category from the list.
6. Enter a description.

Example Income Transaction:
Date: 2026-05-18
Type: income
Amount: 2000
Category: Salary
Description: Salary for May

Example Expense Transaction:
Date: 2026-05-18
Type: expense
Amount: 120
Category: Food
Description: Groceries

Reports:
CSV report:
- The CSV report is saved in reports/finance_report.csv.
- It contains transaction data and can be opened in Excel or Google Sheets.

JSON report:
- The JSON report is saved in reports/finance_report.json.
- It contains balance summary, category statistics, and all transactions.

Course Topics Used:
- Variables and data types
- Lists
- Dictionaries
- Functions
- Classes and objects
- Modules
- Loops and conditions
- File handling with JSON and CSV
- Exception handling
- Date validation
- String methods
- User input validation

Error Handling:
The program handles different input errors, including:
- Invalid transaction type
- Invalid amount
- Negative or zero amount
- Empty category or description
- Invalid date format
- Invalid menu option
- Missing or empty data file

Future Improvements:
In the future, this project can be improved by adding:
- Graphical user interface
- Charts for category statistics
- User accounts
- Budget limits
- Search by date range
- Web version using Flask
