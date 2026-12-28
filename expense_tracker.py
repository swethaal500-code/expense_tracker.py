import csv
from datetime import datetime

expenses = []

while True:
    print("\n--- EXPENSE TRACKER ---")

    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date! Try again.")
        continue

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        continue

    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be positive!")
            continue
    except ValueError:
        print("Enter a valid amount!")
        continue

    expense = {
        "Date": date,
        "Category": category,
        "Amount": amount
    }

    expenses.append(expense)

    choice = input("Add another expense? (yes/no): ")
    if choice.lower() != "yes":
        break

# Calculate category totals
totals = {}

for expense in expenses:
    category = expense["Category"]
    totals[category] = totals.get(category, 0) + expense["Amount"]

print("\n--- CATEGORY TOTALS ---")

for category, total in totals.items():
    print(category, ":", total)

# Save expenses to CSV
with open("expenses.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["Date", "Category", "Amount"]
    )
    writer.writeheader()
    writer.writerows(expenses)

print("\nExpenses saved to expenses.csv")