import csv

expenses = []

# ------------------ FUNCTIONS ------------------ #

def add_expense():
    name = input("Enter expense name: ")
    try:
        amount = float(input("Enter amount: ₹"))
        expenses.append({"name": name, "amount": amount})
        print("✅ Expense added successfully!")
    except ValueError:
        print("❌ Invalid amount! Please enter a number.")

def show_expenses():
    if not expenses:
        print("⚠️ No expenses found.")
        return
    
    print("\n📋 Your Expenses:")
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. {exp['name']} - ₹{exp['amount']}")

def total_expense():
    total = sum(exp["amount"] for exp in expenses)
    print(f"💰 Total Expense: ₹{total}")

def save_expenses():
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Amount"])
        for exp in expenses:
            writer.writerow([exp["name"], exp["amount"]])
    print("💾 Expenses saved successfully!")

def load_expenses():
    try:
        with open("expenses.csv", "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                expenses.append({
                    "name": row["Name"],
                    "amount": float(row["Amount"])
                })
    except FileNotFoundError:
        print("📁 No previous data found. Starting fresh.")

# ------------------ MAIN PROGRAM ------------------ #

load_expenses()

while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        show_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        save_expenses()
        print("👋 Exiting program. Goodbye!")
        break
    else:
        print("❌ Invalid choice. Try again.")