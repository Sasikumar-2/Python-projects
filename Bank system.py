from abc import ABC, abstractmethod
import datetime

# 🏗 Abstract Base Class
class BankAccount(ABC):
    def __init__(self, name, balance):
        self.name = name.strip()
        self.__balance = balance
        self.transactions = []

    @abstractmethod
    def account_type(self):
        pass

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self._add_transaction(f"Deposited ₹{amount}")
            print(f"Deposited: ₹{amount}")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            self._add_transaction(f"Withdrawn ₹{amount}")
            print(f"Withdrawn: ₹{amount}")
        else:
            print("Insufficient balance")

    def get_balance(self):
        return self.__balance

    def _add_transaction(self, message):
        time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions.append(f"{time} - {message}")

    def show_transactions(self):
        if not self.transactions:
            print("No transactions yet.")
            return

        print("\nTransaction History:")
        for t in self.transactions:
            print(t)

    def save_to_file(self):
        filename = f"{self.name}_transactions.txt"
        try:
            with open(filename, "w", encoding="utf-8"):  # ✅ FIXED
                with open(filename, "w", encoding="utf-8") as f:
                    for t in self.transactions:
                        f.write(t + "\n")
            print(f"Transactions saved to {filename}")
        except Exception as e:
            print("Error saving file:", e)


# 🏦 Savings Account
class SavingsAccount(BankAccount):
    MIN_BALANCE = 500

    def account_type(self):
        return "Savings Account"

    def withdraw(self, amount):
        if self.get_balance() - amount < self.MIN_BALANCE:
            print("Cannot withdraw: Minimum balance must be maintained")
        else:
            super().withdraw(amount)


# 🏢 Current Account
class CurrentAccount(BankAccount):
    OVERDRAFT_LIMIT = 2000

    def account_type(self):
        return "Current Account"

    def withdraw(self, amount):
        if amount <= self.get_balance() + self.OVERDRAFT_LIMIT:
            # safer balance update using parent method logic
            new_balance = self.get_balance() - amount
            self._BankAccount__balance = new_balance
            self._add_transaction(f"Withdrawn ₹{amount} (Overdraft)")
            print(f"Withdrawn: ₹{amount}")
        else:
            print("Overdraft limit exceeded")


# 🧪 Menu System
def main():
    print("🏦 Welcome to Bank System")
    accounts = {}

    while True:
        print("\n1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Transaction History")
        print("6. Save Transactions")
        print("7. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Enter name: ").strip()
            acc_type = input("Type (savings/current): ").lower().strip()

            try:
                balance = float(input("Enter initial balance: "))
            except ValueError:
                print("Invalid balance")
                continue

            if acc_type == "savings":
                accounts[name] = SavingsAccount(name, balance)
            elif acc_type == "current":
                accounts[name] = CurrentAccount(name, balance)
            else:
                print("Invalid account type")
                continue

            print("Account created successfully!")

        elif choice == "2":
            name = input("Enter name: ").strip()
            if name in accounts:
                try:
                    amount = float(input("Enter amount: "))
                    accounts[name].deposit(amount)
                except ValueError:
                    print("Invalid amount")
            else:
                print("Account not found")

        elif choice == "3":
            name = input("Enter name: ").strip()
            if name in accounts:
                try:
                    amount = float(input("Enter amount: "))
                    accounts[name].withdraw(amount)
                except ValueError:
                    print("Invalid amount")
            else:
                print("Account not found")

        elif choice == "4":
            name = input("Enter name: ").strip()
            if name in accounts:
                print("Balance:", accounts[name].get_balance())
            else:
                print("Account not found")

        elif choice == "5":
            name = input("Enter name: ").strip()
            if name in accounts:
                accounts[name].show_transactions()
            else:
                print("Account not found")

        elif choice == "6":
            name = input("Enter name: ").strip()
            if name in accounts:
                accounts[name].save_to_file()
            else:
                print("Account not found")

        elif choice == "7":
            print("Thank you!")
            break

        else:
            print("Invalid choice")


# ▶ Run
if __name__ == "__main__":
    main()