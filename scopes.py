# =========================================================
#                    VARIABLE SCOPES
# =========================================================

# LEGB Rule:
# L -> Local     (inside current function)
# E -> Enclosing (inside outer/nested function)
# G -> Global    (at top level of script)
# B -> Built-in  (Python keywords/functions like len, print)


# 1. WAP to demonstrate Local Scope
# def show():
#     x = 10   # local variable
#     print("Inside function:", x)
#
# show()

"""
Inside function: 10
"""


# 2. WAP to demonstrate Global Scope
# x = 50   # global variable
#
# def display():
#     print("Inside function:", x)
#
# display()
# print("Outside function:", x)

"""
Inside function: 50
Outside function: 50
"""


# 3. WAP to modify a global variable inside a function using global keyword
# count = 0
#
# def increment():
#     global count
#     count += 1
#
# increment()
# increment()
# print("Count:", count)

"""
Count: 2
"""


# 4. WAP to demonstrate Enclosing Scope and nonlocal keyword
# def outer():
#     msg = "hello"
#
#     def inner():
#         nonlocal msg
#         msg = "hi"
#         print("Inner:", msg)
#
#     inner()
#     print("Outer:", msg)
#
# outer()

"""
Inner: hi
Outer: hi
"""
