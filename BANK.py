class BankAccount: 
    def __init__(self, account_number, balance):
        self.__account_number = account_number
        self.__balance = balance 

    def deposit (self,amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance


account_1 = BankAccount("12345678",5000) 
account_1.deposit(1000)

print(account_1.get_balance())