import math

print("Welcome Saleha to Week 3 Day 1 practice!")

print(f"Saleha is using the math module. Square root of 16 is {math.sqrt(16)}")

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}")

class Student(Person):
    def __init__(self, name, age, student_id, major):
        super().__init__(name, age)
        self.student_id = student_id
        self.major = major

    def display_info(self):
        super().display_info()
        print(f"Student ID: {self.student_id}, Major: {self.major}")

saleha_student = Student("Saleha", 24, "S12345", "Computer Science")
saleha_student.display_info()

class BankAccount:
    def __init__(self, owner, initial_balance):
        self.owner = owner
        self.__balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Saleha deposited ${amount}. New Balance: ${self.__balance}")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Saleha withdrew ${amount}. New Balance: ${self.__balance}")
        else:
            print("Saleha cannot withdraw that amount.")

    def get_balance(self):
        return self.__balance

saleha_account = BankAccount("Saleha", 5000)
saleha_account.deposit(1500)
saleha_account.withdraw(2000)
saleha_account.withdraw(10000)
print(f"Saleha's Final Balance: ${saleha_account.get_balance()}")
