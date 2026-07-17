from abc import ABC, abstractmethod

# ----------------------------
# Abstract Class
# ----------------------------
class Account(ABC):
    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self.__balance = balance  # Private attribute

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"{amount} deposited successfully.")
        else:
            print("Invalid amount.")

    @abstractmethod
    def withdraw(self, amount):
        pass

    def display_info(self):
        print("\n------ Account Information ------")
        print("Name:", self.name)
        print("Account Number:", self.account_number)
        print("Balance:", self.__balance)


# ----------------------------
# Savings Account
# ----------------------------
class SavingsAccount(Account):

    def withdraw(self, amount):
        if amount <= self.balance:
            # Access private balance through name mangling
            self._Account__balance -= amount
            print(f"{amount} withdrawn successfully.")
        else:
            print("Insufficient balance.")


# ----------------------------
# Current Account
# ----------------------------
class CurrentAccount(Account):

    def withdraw(self, amount):
        fee = 10                #this fee indicate service charge
        total = amount + fee 

        if total <= self.balance:
            self._Account__balance -= total
            print(f"{amount} withdrawn.")
            print("Service Charge:", fee)
        else:
            print("Insufficient balance.")


# ----------------------------
# Main Program
# ----------------------------
account = SavingsAccount("Tsega",1000123,5000)

while True:

    print("\n===== THIS IS ADDIS BANK  MENU =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Display Account")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter deposit amount: "))
        account.deposit(amount)

    elif choice == "2":
        amount = float(input("Enter withdrawal amount: "))
        account.withdraw(amount)

    elif choice == "3":
        print("Current Balance:", account.balance)

    elif choice == "4":
        account.display_info()

    elif choice == "5":
        print("Thank you for using our bank.")
        break

    else:
        print("you selected wrong choice.")