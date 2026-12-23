class BankAccount:
    def __init__(self, account_holder, balance, records=[]):
        self.account_holder = account_holder
        self.balance = balance
        self.records = [] if records is None else records
    
    def deposit(self, amount): # only positives
        try:
            amount = int(amount)
            if amount <= 0:
                print("Amount must be positive")
                return
            else:
                self.balance += amount
                self.records.append(("deposit", amount))
                print("Deposited $", amount)
        except ValueError:
            print("Invalid amount. Must be an int")

    def withdrawl(self, amount):
        try:
            amount = int(amount)
            if amount <= 0:
                print("Amount must be positive")
                return
            else: 
                self.balance -= amount
                self.records.append(("withdrawl", amount))
                print("Withdrew $", amount)
        except ValueError:
            print("Invalid amount. Must be an int")

    def balance_display(self):
        print(f"Current balance for {self.account_holder}: ${self.balance}")

    def transaction_history(self):
        print(f"Transaction history for {self.account_holder}:")
        for transaction in self.records:
            print(transaction)

if __name__ == "__main__": # always run this code, when file is executed
    account_holder = input("Enter account holder name: ")
    balance = float(input("Enter initial balance: "))
    account = BankAccount(account_holder, balance)

    while True:
        print("Options: ")
        choice = input("""
            1. Deposit
            2. Withdraw
            3. Check Balance
            4. Transaction History
            5. Exit
        """)

        if choice == "1":
            amount = input("Enter deposit amount: ")
            account.deposit(amount)
        elif choice == "2":
            amount = input("Enter withdrawal amount: ") # remove float conversion
            account.withdrawl(amount)
        elif choice == "3":
            account.balance_display()
        elif choice == "4":
            account.transaction_history()
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")
            continue
