class BankSystem:

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


bank1 = BankSystem()
bank2 = BankSystem()

print(bank1 is bank2)
message=("Welcome to ADDIS BANK MANAGEMENT SYSTEM")
print("Notification:", message)