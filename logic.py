import csv
import os

expenses = []

def add_expense(category, amount, filename="expenses.csv"):
    if not category:
        raise ValueError("Category cannot be empty")

    try:
        amount = float(amount)
    except ValueError:
        raise ValueError("Amount must be numeric")

    # Add to memory
    expenses.append((category, amount))

    # Compute running total
    running_total = sum(a for _, a in expenses)

    file_exists = os.path.exists(filename)

    with open(filename, "a", newline="") as f:
        writer = csv.writer(f)

        # Write header only once
        if not file_exists:
            writer.writerow(["Category", "Amount", "RunningTotal"])

        writer.writerow([category, amount, running_total])

    return expenses


def calculate_total():
    return sum(amount for _, amount in expenses)


def load_csv(filename="expenses.csv"):
    global expenses
    expenses = []

    if not os.path.exists(filename):
        return []

    with open(filename, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            category = row["Category"]
            amount = float(row["Amount"])
            expenses.append((category, amount))

    return expenses


def save_csv(filename="expenses.csv"):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Category", "Amount", "RunningTotal"])

        total = 0
        for category, amount in expenses:
            total += amount
            writer.writerow([category, amount, total])