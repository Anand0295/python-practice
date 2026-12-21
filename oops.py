# =========================================================
#             OOPS (CLASSES & OBJECTS)
# =========================================================

# ┌──► class ClassName:
# │        def __init__(self, args):
# │            self.attr = args       ──► Instance attributes
# │        def method(self):
# └────────    # behavior             ──► Instance method


# 1. WAP to create a simple Student class and display details
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def show(self):
#         print("Name:", self.name)
#         print("Age:", self.age)
#
# s1 = Student("Anand", 22)
# s1.show()

"""
Name: Anand
Age: 22
"""


# 2. WAP to demonstrate class variable vs instance variable
# class Employee:
#     company = "TechCorp"   # class variable
#
#     def __init__(self, name, salary):
#         self.name = name       # instance variable
#         self.salary = salary   # instance variable
#
#     def details(self):
#         print(self.name, self.salary, Employee.company)
#
# e1 = Employee("Ravi", 50000)
# e2 = Employee("Priya", 60000)
# e1.details()
# e2.details()

"""
Ravi 50000 TechCorp
Priya 60000 TechCorp
"""


# 3. WAP to create a Calculator class with add, sub, mul, div methods
# class Calculator:
#     def add(self, a, b):
#         return a + b
#
#     def sub(self, a, b):
#         return a - b
#
#     def mul(self, a, b):
#         return a * b
#
#     def div(self, a, b):
#         if b == 0:
#             return "Cannot divide by zero"
#         return a / b
#
# calc = Calculator()
# print(calc.add(10, 5))
# print(calc.mul(10, 5))

"""
15
50
"""


# 4. WAP to demonstrate encapsulation using private attributes
# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self.__balance = balance   # private attribute
#
#     def deposit(self, amount):
#         self.__balance += amount
#
#     def get_balance(self):
#         return self.__balance
#
# acc = BankAccount("Anand", 1000)
# acc.deposit(500)
# print("Balance:", acc.get_balance())

"""
Balance: 1500
"""


# 5. WAP to demonstrate @classmethod and @staticmethod
# class Demo:
#     school = "ABC School"
#
#     @classmethod
#     def change_school(cls, new_name):
#         cls.school = new_name
#
#     @staticmethod
#     def greet():
#         print("Welcome to school!")
#
# Demo.greet()
# Demo.change_school("XYZ School")
# print(Demo.school)

"""
Welcome to school!
XYZ School
"""
