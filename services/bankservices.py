class BankService:
    pass



    def deposit(self, account,amount):
        account.balance+=amount
        account.transactions.append(amount)
        account.add_transaction("deposit", amount)

    
    def withdraw(self, account, amount):
        if amount > account.balance:
             print("Invalid amount")
        else:
            account.balance -= amount
            account.transactions.append(-amount)
            account.add_transaction("withdraw", amount)