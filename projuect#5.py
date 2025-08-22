class Banking:
    def __init__(self, oner, balance):
        self.oner = oner
        self._balance = balance

    def set_name(self):
        print(f"{self.oner}")
        return self._balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print(
                f"deposit was secssfuly {self.oner} you'r new account balance ${self._balance}")
        else:
            print("amount must be posetive!")

    def withdraw(self, amount):
        if amount > self._balance:
            print("Inseficent balance")
        elif amount < 0:
            print("amount must be posetive")
        else:
            self._balance -= amount
            print(
                f"withdraw secssesfuly {self.oner} new balance is ${self._balance}")


acc1 = Banking("Johne", 500)
print(acc1._balance)
acc1.deposit(200)
acc1.withdraw(300)

acc2 = Banking("Givanni", 900)
print(acc2._balance)
acc2.deposit(150)
acc2.withdraw(500)

acc3 = Banking("Baby", 1100)
print(acc3._balance)
acc3.deposit(300)
acc3.withdraw(100)
