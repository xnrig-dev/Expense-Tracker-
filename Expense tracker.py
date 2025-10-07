import json
import datetime

def load_data():
    try:
        with open("expenses.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_data(data):
    with open("expenses.json", "w") as f:
        json.dump(data, f, indent=4)

def add_expense():
    amount = float(input("Enter amount: ₹"))
    category = input("Enter category (food, travel, etc): ")
    note = input("Enter note: ")
    date = str(datetime.date.today())

    expenses.append({"amount": amount, "category": category, "note": note, "date": date})
    save_data(expenses)
    print("✅ Expense added successfully!\n")

def view_summary():
    total = sum(e['amount'] for e in expenses)
    print(f"💰 Total spent: ₹{total}")
    for c in set(e['category'] for e in expenses):
        cat_total = sum(e['amount'] for e in expenses if e['category'] == c)
        print(f" - {c}: ₹{cat_total}")

expenses = load_data()

while True:
    print("\n1. Add Expense\n2. View Summary\n3. Exit")
    choice = input("Choose option: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_summary()
    elif choice == "3":
        break
    else:
        print("❌ Invalid choice!")