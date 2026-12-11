import csv
from datetime import datetime

expenses = []

# Function to add an expense
def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date! Please enter the correct date.")
        return

    category = input("Enter expense category: ")

    if category.strip() == "":
        print("Category cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    expense = {
        "date": date,
        "category": category,
        "amount": amount
    }

    expenses.append(expense)

    print("Expense added successfully!")


# Function to show total spending
def show_total():
    totals = {}

    for expense in expenses:
        category = expense["category"]

        if category in totals:
            totals[category] += expense["amount"]
        else:
            totals[category] = expense["amount"]

    print("\nTotal Spending by Category:")

    for category, amount in totals.items():
        print(category, ":", amount)


# Function to save expenses in CSV file
def save_expenses():
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["date", "category", "amount"]
        )

        writer.writeheader()
        writer.writerows(expenses)

    print("Expenses saved successfully in expenses.csv!")


# Main program
while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. Show Total Spending")
    print("3. Save Expenses")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        show_total()

    elif choice == "3":
        save_expenses()

    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Try again.")
