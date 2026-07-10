
class Account:
     def __init__(self, customer_fname, customer_lname, customer_phone, account_number, balance):
        self.customer_fname = customer_fname
        self.customer_lname = customer_lname
        self.customer_phone = customer_phone
        self._account_number = account_number  # Protected attribute
        self.__balance = balance              # Private attribute

    # Method to print the account details cleanly
     def display_info(self):
        print(f"Customer Name: {self.customer_fname} {self.customer_lname}")
        print(f"Phone: {self.customer_phone}")
        print(f"Account Number: {self._account_number}")
        # To access a private attribute (__balance) inside the class, use self.__balance
        print(f"Balance: {self.__balance}")

# Creating a single account object with all the details
my_account = Account("Yeabsira", "Getu", "0909000509", "1000011001100", 5000)


print("--- print created account")
my_account.display_info()


