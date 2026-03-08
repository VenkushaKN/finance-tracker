from file_handler import load_data
import csv

def monthly_report():
    data = load_data()

    total = 0

    for exp in data:
        total += exp["amount"]

    print("\nTotal Monthly Expense:", total)

def category_report():
    data = load_data()

    report = {}

    for exp in data:
        cat = exp["category"]

        if cat not in report:
            report[cat] = 0

        report[cat] += exp["amount"]

    print("\nCategory Wise Spending")

    for cat, amount in report.items():
        print(cat, ":", amount)

def export_csv():
    data = load_data()

    with open("exports/expenses.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Date", "Category", "Amount", "Description"])

        for exp in data:
            writer.writerow([
                exp["date"],
                exp["category"],
                exp["amount"],
                exp["description"]
            ])

    print("Data exported to exports/expenses.csv")