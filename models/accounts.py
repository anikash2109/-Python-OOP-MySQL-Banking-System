from db.connections import DBconnection

class Account:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance
        self.transactions = []
        self.db = DBconnection()
        

        

    

# Creating Deposit method
    def deposit(self,amount):
        self.balance+=amount
        self.transactions.append(f"Deposited amount {amount}")
        print(f" Deposited amount of {amount}")
        print(f"Balance after adding  amount: {self.balance}")
        self.db.insert_transaction(self.account_id, "deposit", amount)



# Creating withdrawn method
    def withdrawn(self, amount):
        if amount>self.balance:
            print(f"Invalid amount")
        else:
            self.balance-=amount
            self.transactions.append(f"Withdrew amount: {amount}")
            print(f"Withdrawn amount: {amount}")
            print(f"Balance after withdrawing: {self.balance}")
            self.db.insert_transaction(self.account_id, "withdraw", amount)



# Creating a method to show balance
    def show_balance(self):
        print(f"Updated current balance: {self.balance}")



# Creating method to show all the transactions 
    def show_transactions(self):
        for x in self.transactions:
            print(f"Transactions: {self.transactions}")



# Creating a method to save to the database:


    def save_to_db(self):
        self.account_id = self.db.insert_account(self.name,self.balance)


# Creating this method to add inside account class 
    def add_transaction(self, typee, amount):
        self.db.insert_transaction(self.account_id, typee, amount)













        