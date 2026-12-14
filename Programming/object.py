class Person:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance


aidan = Person('Aidan', 100)

def withdraw(user,amount):
    user.balance -= amount

withdraw(aidan,20)

print(aidan.balance)


