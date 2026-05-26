# Importing mysql connector
import mysql.connector

# Creating Class DB connection to connect to mysql workbench
class DBconnection:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "Swamisamartha2109",
            database = "bank_db"
        )
        
        self.cursor = self.conn.cursor()


# Creating first method inside Connection class

    def insert_account(self, name, balance):
        sql = "Insert into accounts (name, balance) values (%s,%s)"
        values = (name, balance)

        self.cursor.execute(sql,values)
        self.conn.commit()
        return self.cursor.lastrowid
    

    def insert_transaction(self, account_id, typee, amount):
        sql = "INSERT INTO transactions (account_id, typee, amount) VALUES (%s, %s, %s)"
        values = (account_id, typee, amount)

        self.cursor.execute(sql, values)
        self.conn.commit()

connection = DBconnection()
print("Connected Succesfully")
