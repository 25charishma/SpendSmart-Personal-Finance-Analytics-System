
from dataclasses import dataclass, asdict
from datetime import datetime
import json
import csv
import pandas as pd


# File names
JSON_FILE = "transactions.json"
CSV_FILE = "transactions.csv"


# Dataclass
@dataclass
class Transaction:
    transaction_id: str
    transaction_name: str
    transaction_type: str
    category: str
    amount: float
    transaction_date: str


# Lambda function
calculate_average = lambda total, count: total / count if count else 0


# Calculate income and expenses
def calculate_totals(transactions):

    income = sum(
        t.amount for t in transactions
        if t.transaction_type == "Income"
    )

    expenses = sum(
        t.amount for t in transactions
        if t.transaction_type == "Expense"
    )

    return income, expenses


# Daily financial report
def daily_report(transactions):

    print("\n--- DAILY FINANCIAL REPORT ---")

    date = input("Enter Date (DD-MM-YYYY): ").strip()

    try:
        date = datetime.strptime(
            date, "%d-%m-%Y"
        ).strftime("%d-%m-%Y")

    except ValueError:
        print("Invalid date format!")
        return

    # List comprehension
    result = [
        t for t in transactions
        if t.transaction_date == date
    ]

    if not result:
        print("No transactions found.")
        return

    for t in result:
        print("\nTransaction ID:", t.transaction_id)
        print("Name:", t.transaction_name)
        print("Type:", t.transaction_type)
        print("Category:", t.category)
        print(f"Amount: Rs. {t.amount:.2f}")
        print("Date:", t.transaction_date)

    income, expenses = calculate_totals(result)

    print("\nDaily Income: Rs.", income)
    print("Daily Expenses: Rs.", expenses)
    print("Daily Balance: Rs.", income - expenses)


# Monthly financial report
def monthly_report(transactions):

    month = input("Enter Month (MM-YYYY): ").strip()

    try:
        valid_month = datetime.strptime(
            month, "%m-%Y"
        ).strftime("%m-%Y")

    except ValueError:
        print("Invalid month format!")
        return

    result = [
        t for t in transactions
        if datetime.strptime(
            t.transaction_date, "%d-%m-%Y"
        ).strftime("%m-%Y") == valid_month
    ]

    if not result:
        print("No transactions found.")
        return

    print("\n--- MONTHLY FINANCIAL REPORT ---")

    for t in result:
        print("\nTransaction ID:", t.transaction_id)
        print("Name:", t.transaction_name)
        print("Type:", t.transaction_type)
        print("Category:", t.category)
        print(f"Amount: Rs. {t.amount:.2f}")
        print("Date:", t.transaction_date)

    income, expenses = calculate_totals(result)

    savings = income - expenses

    print("\nMonthly Income: Rs.", income)
    print("Monthly Expenses: Rs.", expenses)
    print("Monthly Savings: Rs.", savings)


# Personal finance summary
def financial_summary(transactions):

    if not transactions:
        print("No transaction records available.")
        return

    income, expenses = calculate_totals(transactions)

    savings = income - expenses

    expense_list = [
        t.amount for t in transactions
        if t.transaction_type == "Expense"
    ]

    average = calculate_average(
        expenses, len(expense_list)
    )

    print("\n--- FINANCIAL SUMMARY ---")

    print("Total Transactions:", len(transactions))

    print(f"Total Income: Rs. {income:.2f}")

    print(f"Total Expenses: Rs. {expenses:.2f}")

    print(f"Total Savings: Rs. {savings:.2f}")

    print(f"Average Expense: Rs. {average:.2f}")

    if income > 0:
        savings_rate = (savings / income) * 100
        print(f"Savings Rate: {savings_rate:.2f}%")

    if expense_list:
        highest = max(expense_list)
        print(f"Highest Expense: Rs. {highest:.2f}")


# Category-wise expense analysis
def category_summary(transactions):

    category_totals = {}

    for t in transactions:

        if t.transaction_type == "Expense":

            category = t.category

            if category in category_totals:
                category_totals[category] += t.amount

            else:
                category_totals[category] = t.amount

    print("\n--- CATEGORY-WISE EXPENSE REPORT ---")

    if not category_totals:
        print("No expenses available.")
        return

    for category, total in category_totals.items():
        print(f"{category}: Rs. {total:.2f}")


# Budget analysis
def budget_summary(transactions):

    print("\n--- BUDGET ANALYSIS ---")

    try:
        budget = float(input("Enter Budget: "))

        if budget <= 0:
            print("Budget must be greater than zero.")
            return

    except ValueError:
        print("Invalid budget amount!")
        return

    income, expenses = calculate_totals(transactions)

    remaining = budget - expenses

    print(f"Total Budget: Rs. {budget:.2f}")
    print(f"Total Expenses: Rs. {expenses:.2f}")
    print(f"Remaining Budget: Rs. {remaining:.2f}")

    if expenses <= budget:
        print("Status: Within Budget")

    else:
        print("Status: Budget Exceeded")


# Export records to CSV
def export_csv(transactions):

    if not transactions:
        print("No records available to export.")
        return

    try:
        with open(
            CSV_FILE, "w",
            newline="",
            encoding="utf-8"
        ) as file:

            fieldnames = [
                "transaction_id",
                "transaction_name",
                "transaction_type",
                "category",
                "amount",
                "transaction_date"
            ]

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()

            for t in transactions:
                writer.writerow(asdict(t))

        print("CSV dataset exported successfully!")

    except OSError as error:
        print("Error exporting CSV:", error)


# View CSV dataset using Pandas
def view_csv_dataset():

    try:
        df = pd.read_csv(CSV_FILE)

        print("\n--- TRANSACTION CSV DATASET ---")

        print(df)

        print("Total Records:", len(df))

        print("Total Columns:", len(df.columns))

        print("Column Names:")
        print(df.columns.tolist())

    except FileNotFoundError:
        print("Export CSV dataset first.")

    except (
        pd.errors.EmptyDataError,
        pd.errors.ParserError
    ) as error:
        print("Error reading CSV:", error)


# View JSON dataset using Pandas
def view_json_dataset():

    try:
        df = pd.read_json(
            JSON_FILE,
            convert_dates=False
        )

        print("\n--- TRANSACTION JSON DATASET ---")

        print(df)

        print("Total Records:", len(df))

        print("Total Columns:", len(df.columns))

        print("Column Names:")
        print(df.columns.tolist())

    except FileNotFoundError:
        print("JSON file not found.")

    except (ValueError, TypeError) as error:
        print("Error reading JSON:", error)


# Main function
def main():

    try:
        with open(JSON_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        # Convert dictionaries into Transaction objects
        transactions = [
            Transaction(**record) for record in data
        ]

        print("Previous records loaded successfully!")

    except FileNotFoundError:
        print("Starting new transaction records.")
        transactions = []

    except (json.JSONDecodeError, TypeError, ValueError) as error:
        print("Error loading JSON file:", error)
        return

    while True:

        print("\n" + "=" * 50)
        print("                    SPENDSMART ")
        print("       Personal Finance Analytics System")
        print("=" * 50)

        print("1. Daily Financial Report")
        print("2. Monthly Financial Report")
        print("3. Financial Summary")
        print("4. Category-wise Expense Report")
        print("5. Budget Analysis")
        print("6. Export Dataset to CSV")
        print("7. View CSV Dataset using Pandas")
        print("8. View JSON Dataset using Pandas")
        print("9. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            daily_report(transactions)

        elif choice == "2":
            monthly_report(transactions)

        elif choice == "3":
            financial_summary(transactions)

        elif choice == "4":
            category_summary(transactions)

        elif choice == "5":
            budget_summary(transactions)

        elif choice == "6":
            export_csv(transactions)

        elif choice == "7":
            view_csv_dataset()

        elif choice == "8":
            view_json_dataset()

        elif choice == "9":
            print("\nThank you for using SpendSmart!")
            break

        else:
            print("Invalid choice! Select 1 to 9.")


# Program execution
if __name__ == "__main__":
    main()
