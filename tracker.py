import json
import os
from datetime import datetime

# Define paths based on the professional folder structure
DATA_DIR = 'data'
FILE_NAME = os.path.join(DATA_DIR, 'expenses.json')

def ensure_data_setup():
    """Ensures the data directory and JSON file exist before reading/writing."""
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

def load_expenses():
    """Loads expenses from the JSON file."""
    ensure_data_setup()
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, 'r') as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []

def save_expenses(expenses):
    """Saves the expenses list to the JSON file."""
    ensure_data_setup()
    with open(FILE_NAME, 'w') as file:
        json.dump(expenses, file, indent=4)

def add_expense(expenses):
    """Prompts user to add a new expense."""
    try:
        amount = float(input("Enter amount: ₹"))
        category = input("Enter category (e.g., Food, Travel, Rent): ").strip().title()
        description = input("Enter brief description: ").strip()
        date = datetime.now().strftime("%Y-%m-%d %H:%M")

        expense = {
            "amount": amount,
            "category": category,
            "description": description,
            "date": date
        }
        
        expenses.append(expense)
        save_expenses(expenses)
        print("\n✅ Expense added successfully!")
    except ValueError:
        print("\n❌ Invalid input. Please enter a numerical value for the amount.")

def view_expenses(expenses):
    """Displays all recorded expenses."""
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    print(f"{'Date':<18} | {'Category':<15} | {'Amount':<10} | {'Description'}")
    print("-" * 65)
    for exp in expenses:
        print(f"{exp['date']:<18} | {exp['category']:<15} | ₹{exp['amount']:<9.2f} | {exp['description']}")

def category_summary(expenses):
    """Shows total expenses grouped by category."""
    if not expenses:
        print("\nNo expenses to summarize.")
        return

    summary = {}
    for exp in expenses:
        cat = exp['category']
        summary[cat] = summary.get(cat, 0) + exp['amount']

    print("\n--- Category-wise Summary ---")
    for cat, total in summary.items():
        print(f"{cat:<15}: ₹{total:.2f}")

def main():
    """Main application loop."""
    expenses = load_expenses()
    
    while True:
        print("\n=== Expense Tracker 2025 ===")
        print("1. Add an Expense")
        print("2. View All Expenses")
        print("3. View Category Summary")
        print("4. Exit")
        
        choice = input("Choose an option (1-4): ").strip()
        
        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            view_expenses(expenses)
        elif choice == '3':
            category_summary(expenses)
        elif choice == '4':
            print("Exiting Tracker. Have a great day!")
            break
        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()