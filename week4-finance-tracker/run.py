from expense_manager import add_expense, view_expenses, delete_expense
from report_generator import monthly_report, category_report, export_csv

def menu():
    while True:
        print("\n===== Personal Finance Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Monthly Report")
        print("5. Category Report")
        print("6. Export to CSV")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            delete_expense()

        elif choice == "4":
            monthly_report()

        elif choice == "5":
            category_report()

        elif choice == "6":
            export_csv()

        elif choice == "7":
            print("Exiting program...")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    menu()