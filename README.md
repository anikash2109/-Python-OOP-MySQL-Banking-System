# Python OOP + MySQL Banking System

## Overview
This project is a backend-style banking system built using Python Object-Oriented Programming (OOP) and MySQL. It simulates real-world banking operations such as account creation, deposits, withdrawals, and transaction tracking using a service-based architecture.

---

## Features
- Create bank accounts using Python OOP
- Store account data in MySQL database
- Deposit and withdraw money using service layer
- Maintain transaction history in database
- Clean separation of concerns (Models, Services, DB, Utils)
- Formatted output for better readability

---

## Architecture
- **Models** → Account class (data structure)
- **Services** → BankService (business logic)
- **DB Layer** → MySQL connection & queries
- **Utils** → Helper functions (formatting)

---

## Technologies Used
- Python
- MySQL
- MySQL Connector
- Object-Oriented Programming (OOP)

---

## Database Tables
- accounts (account_id, name, balance)
- transactions (transaction_id, account_id, type, amount, timestamp)

---

## What I Learned
- OOP design principles
- Service layer architecture
- Database integration with Python
- Real-world backend system design
- Clean code separation

---

## How to Run
1. Install MySQL and create database
2. Run SQL tables provided in project
3. Install dependencies:
   pip install mysql-connector-python
4. Run:
   python main.py