# =========================================================
#                     INHERITANCE
# =========================================================

# ┌──► class Parent:
# │        # parent methods
# │
# └──► class Child(Parent):
#          # inherits parent methods + adds its own


# 1. Single Inheritance
# class Animal:
#     def speak(self):
#         print("Animal makes a sound")
#
# class Dog(Animal):
#     def bark(self):
#         print("Dog barks")
#
# d = Dog()
# d.speak()
# d.bark()

"""
Animal makes a sound
Dog barks
"""


# 2. Multi-level Inheritance
# class Grandparent:
#     def home(self):
#         print("Grandparent home")
#
# class Parent(Grandparent):
#     def car(self):
#         print("Parent car")
#
# class Child(Parent):
#     def bike(self):
#         print("Child bike")
#
# c = Child()
# c.home()
# c.car()
# c.bike()

"""
Grandparent home
Parent car
Child bike
"""


# 3. Multiple Inheritance
# class Father:
#     def skills_a(self):
#         print("Driving")
#
# class Mother:
#     def skills_b(self):
#         print("Cooking")
#
# class Child(Father, Mother):
#     pass
#
# c = Child()
# c.skills_a()
# c.skills_b()

"""
Driving
Cooking
"""


# 4. Using super() to call Parent constructor
# class Person:
#     def __init__(self, name):
#         self.name = name
#
# class Student(Person):
#     def __init__(self, name, roll_no):
#         super().__init__(name)
#         self.roll_no = roll_no
#
#     def show(self):
#         print(self.name, self.roll_no)
#
# s = Student("Anand", 101)
# s.show()

"""
Anand 101
"""


# 5. Method Overriding (Polymorphism)
# class Shape:
#     def area(self):
#         return 0
#
# class Square(Shape):
#     def __init__(self, side):
#         self.side = side
#
#     def area(self):
#         return self.side * self.side
#
# sq = Square(4)
# print("Area:", sq.area())

"""
Area: 16
"""
