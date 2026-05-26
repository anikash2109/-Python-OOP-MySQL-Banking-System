# Importing all the classes 
from models.accounts import Account
from services.bankservices import BankService
from utils.helpers import print_line, format_money


# Creating an object class for the Account
account1 = Account("Aniket", 89000)
account1.save_to_db()

account1.deposit(10000)
account1.withdrawn(3000)

print(account1.show_balance())
print("Balance", format_money(account1.balance))
print(account1.account_id)
print_line()



service = BankService()
service.deposit(account1, 2000)


service.withdraw(account1, 1000)


