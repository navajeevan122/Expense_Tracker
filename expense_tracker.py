import csv
from datetime import datetime

FILE_NAME = "expenses.csv"

def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print(" Expense added successfully!\n")


def view_expenses():
    print("\n--- All Expenses ---")
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)  # skip header
        for row in reader:
            print(f"Date: {row[0]}, Category: {row[1]}, Amount: {row[2]}, Desc: {row[3]}")
    print()


def total_expense():
    total = 0
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            total += float(row[2])

    print(f"\n Total Expense: ₹{total}\n")


def category_wise_expense():
    category_total = {}

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            category = row[1]
            amount = float(row[2])
            category_total[category] = category_total.get(category, 0) + amount

    print("\n Category-wise Expenses:")
    for category, amount in category_total.items():
        print(f"{category}: ₹{amount}")
    print()


def main():
    while True:
        print("===== Personal Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Category-wise Expense")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            category_wise_expense()
        elif choice == "5":
            print("👋 Exiting... Thank you!")
            break
        else:
            print(" Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()
