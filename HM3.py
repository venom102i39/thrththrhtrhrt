class BankAccount:
    def __init__(self, owner, number, balance=0):
        self.owner = owner
        self.number = number
        self.balance = balance

    def show_info(self):
        print(f"Власник: {self.owner}, Номер рахунку: {self.number}, Баланс: {self.balance} грн")


class Bank:
    def __init__(self):
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)
        print(f"Рахунок {account.number} додано для {account.owner}")

    def find_account(self, number):
        for acc in self.accounts:
            if acc.number == number:
                return acc
        return None

    def deposit(self, number, amount):
        acc = self.find_account(number)
        if acc:
            acc.balance += amount
            print(f"Поповнено {amount} грн на рахунок {number}")
        else:
            print("Рахунок не знайдено")

    def withdraw(self, number, amount):
        acc = self.find_account(number)
        if acc:
            if acc.balance >= amount:
                acc.balance -= amount
                print(f"Знято {amount} грн з рахунку {number}")
            else:
                print("Недостатньо коштів")
        else:
            print("Рахунок не знайдено")

    def transfer(self, from_number, to_number, amount):
        acc_from = self.find_account(from_number)
        acc_to = self.find_account(to_number)

        if not acc_from or not acc_to:
            print("Рахунок не знайдено")
            return

        if acc_from.balance >= amount:
            acc_from.balance -= amount
            acc_to.balance += amount
            print(f"Переказ {amount} грн з {from_number} на {to_number}")
        else:
            print("Недостатньо коштів для переказу")

    def show_all_accounts(self):
        print("Усі рахунки в банку:")
        for acc in self.accounts:
            acc.show_info()
acc1 = BankAccount("Вася", "5890345", 5000)
acc2 = BankAccount("Мар'яна", "325902", 2000)
bank = Bank()
bank.add_account(acc1)
bank.add_account(acc2)
bank.deposit("5890345", 1500)
bank.withdraw("325902", 500)
bank.transfer("5890345", "325902", 2000)
bank.show_all_accounts()
"""Завдання 3"""