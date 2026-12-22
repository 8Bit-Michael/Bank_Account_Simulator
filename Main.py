class BankAccount:
    def __init__(self, account_holder, balance, records=[]):
        self.account_holder = account_holder
        self.balance = balance
        self.records = [] if records is None else records
    
    def deposit(self, amount):
        self.balance += amount # add amount to balance
        self.records.append(("deposit", amount)) # add to records(string)

    def withdrawl(self, amount):
        if amount > self.balance:
            print("Insufficient funds.")
        else:
            self.balance -= amount # subtract amount from balance
            self.records.append(("withdrawl", amount)) # add to records(string)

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
            amount = float(input("Enter deposit amount: "))
            account.deposit(amount)
        elif choice == "2":
            amount = float(input("Enter withdrawal amount: "))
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
