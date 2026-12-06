class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def show_balance(self):
        print(self.__balance)

account = BankAccount("Yato", 2000)

print(account.owner)
account.show_balance()

            