class Zone:
    def __init__(self):
        self.customers = []
        self.accounts = []

    def addCustomers(self, customers_list):
        self.customers.extend(customers_list)   
        print('Customers are added to the Zone')

    def addAccounts(self, accounts_list):
        self.accounts.extend(accounts_list)   
        print('Accounts are added to the Zone')


class Bank:
    def __init__(self, customers, accounts):
        self.customers = customers
        self.accounts = accounts


class Customer:
    def __init__(self, id, name):
        self.id = id
        self.name = name

    def getInfo(self):
        print(f'Name: {self.name}, Customer ID: {self.id}')

    def getCustomerName(self):
        return self.name


class Account:
    def __init__(self, account_number, balance=2500):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f'Deposited {amount}. New Balance: {self.balance}')


    def getInfo(self):
        print(f'Account Number: {self.account_number}, Balance: {self.balance}')


z1 = Zone()

c1 = Customer(123, "Namitha")
c2 = Customer(456, "Naveen")

a1 = Account(123456789, 2500)
a2 = Account(987654321, 2500)

z1.addCustomers([c1, c2])
z1.addAccounts([a1, a2])

c1.getInfo()
a1.getInfo()

a1.deposit(1500)
a1.getInfo()
