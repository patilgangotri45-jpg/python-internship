import csv
import os
from datetime import datetime

path = os.path.join(os.path.dirname(__file__), "expenses.csv")

def create_file():
    if not os.path.exists(path):
        with open(path, "w", newline="") as file:
            csv.writer(file).writerow(["date", "category", "description", "amount"])

def add_expense():
    while True:
        date = input("Date (YYYY-MM-DD): ")
        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date. Example: 2026-12-24")

    category = input("Category (food, travel, etc): ").strip().lower()
    description = input("Description: ")

    while True:
        try:
            amount = float(input("Amount: "))
            if amount > 0:
                break
            print("Amount must be more than 0.")
        except ValueError:
            print("Enter a number.")

    with open(path, "a", newline="") as file:
        csv.writer(file).writerow([date, category, description, amount])
    print("Saved!")

def read_expenses():
    with open(path, "r", newline="") as file:
        return list(csv.DictReader(file))

def show(rows):
    if not rows:
        print("No expenses found.")
    for row in rows:
        print(row["date"], row["category"], row["description"], row["amount"])

def summary():
    totals = {}
    for row in read_expenses():
        name = row["category"]
        totals[name] = totals.get(name, 0) + float(row["amount"])
    for name, total in totals.items():
        print(name, "-", total)
    print("Grand total:", sum(totals.values()))

create_file()
while True:
    print("\n1. Add  2. View  3. Filter  4. Summary  5. Quit")
    choice = input("Enter choice: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        show(read_expenses())
    elif choice == "3":
        name = input("Category: ").strip().lower()
        show([row for row in read_expenses() if row["category"] == name])
    elif choice == "4":
        summary()
    elif choice == "5":
        break
    else:
        print("Invalid choice.")