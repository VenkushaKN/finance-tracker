from file_handler import load_data, save_data
from datetime import date

def add_expense():
    data = load_data()

    amount = float(input("Enter amount: "))
    category = input("Enter category (Food/Transport/Entertainment/Bills): ")
    description = input("Enter description: ")

    expense = {
        "date": str(date.today()),
        "amount": amount,
        "category": category,
        "description": description
    }

    data.append(expense)
    save_data(data)

    print("Expense added successfully")

def view_expenses():
    data = load_data()

    if not data:
        print("No expenses recorded")
        return

    for i, exp in enumerate(data, start=1):
        print(f"{i}. {exp['date']} | {exp['category']} | {exp['amount']} | {exp['description']}")

def delete_expense():
    data = load_data()

    view_expenses()

    index = int(input("Enter expense number to delete: ")) - 1

    if 0 <= index < len(data):
        removed = data.pop(index)
        save_data(data)
        print("Deleted:", removed)
    else:
        print("Invalid index")
        