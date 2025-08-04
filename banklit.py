import json

class Account:
    def __init__(self, id, name, balance):
        self.id = id
        self.name = name
        self.balance = balance
        self.transactions = [f"Account created with balance ₹{balance}"]

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive.")
            return
        self.balance += amount
        self.transactions.append(f"Deposited: ₹{amount}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdraw amount must be positive.")
            return
        if amount > self.balance:
            print("Insufficient balance.")
            return
        self.balance -= amount
        self.transactions.append(f"Withdrew: ₹{amount}")

    def get_balance(self):
        return self.balance

    def get_history(self):
        return self.transactions

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "balance": self.balance,
            "transactions": self.transactions
        }

    @staticmethod
    def from_dict(data):
        acc = Account(data["id"], data["name"], data["balance"])
        acc.transactions = data["transactions"]
        return acc


class Bank:
    def __init__(self):
        self.accounts = []
        self.next_id = 1

    def create_account(self, name, balance):
        acc = Account(self.next_id, name, balance)
        self.accounts.append(acc)
        print(f"Account created with ID {self.next_id}")
        self.next_id += 1

    def find_account_by_id(self, acc_id):
        for acc in self.accounts:
            if acc.id == acc_id:
                return acc
        return None

    def deposit_to_account(self, acc_id, amount):
        acc = self.find_account_by_id(acc_id)
        if acc:
            acc.deposit(amount)
        else:
            print("Account not found.")

    def withdraw_from_account(self, acc_id, amount):
        acc = self.find_account_by_id(acc_id)
        if acc:
            acc.withdraw(amount)
        else:
            print("Account not found.")

    def show_account_details(self, acc_id):
        acc = self.find_account_by_id(acc_id)
        if acc:
            print(f"Name: {acc.name}, Balance: ₹{acc.balance}")
        else:
            print("Account not found.")

    def show_history(self, acc_id):
        acc = self.find_account_by_id(acc_id)
        if acc:
            for h in acc.get_history():
                print(h)
        else:
            print("Account not found.")

    def save_to_file(self, filename="bank.json"):
        data = {
            "accounts": [acc.to_dict() for acc in self.accounts],
            "next_id": self.next_id
        }
        with open(filename, "w") as f:
            json.dump(data, f, indent=2)
        print("Data saved successfully.")

    def load_from_file(self, filename="bank.json"):
        try:
            with open(filename, "r") as f:
                data = json.load(f)
                self.accounts = [Account.from_dict(acc) for acc in data["accounts"]]
                self.next_id = data["next_id"]
            print("Data loaded successfully.")
        except FileNotFoundError:
            print("No saved data found.")


if __name__ == "__main__":
    bank = Bank()

    while True:
        print("\n=== BankLite Console ===")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. View Balance")
        print("5. View Transaction History")
        print("6. Save Data")
        print("7. Load Data")
        print("0. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Enter name: ")
            balance = int(input("Enter starting balance: "))
            bank.create_account(name, balance)
        elif choice == "2":
            acc_id = int(input("Enter account ID: "))
            amt = int(input("Enter deposit amount: "))
            bank.deposit_to_account(acc_id, amt)
        elif choice == "3":
            acc_id = int(input("Enter account ID: "))
            amt = int(input("Enter withdrawal amount: "))
            bank.withdraw_from_account(acc_id, amt)
        elif choice == "4":
            acc_id = int(input("Enter account ID: "))
            bank.show_account_details(acc_id)
        elif choice == "5":
            acc_id = int(input("Enter account ID: "))
            bank.show_history(acc_id)
        elif choice == "6":
            bank.save_to_file()
        elif choice == "7":
            bank.load_from_file()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")
