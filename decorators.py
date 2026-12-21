# =========================================================
#                      DECORATORS
# =========================================================

# ┌──► @decorator_name
# │    def original_func():
# │        |-------------------------------|
# │        |  Adds extra behavior before   |
# │        |  or after original_func       |
# └────────|  without changing its code    |
#          |-------------------------------|


# 1. WAP to create a simple decorator that prints a message before and after a function
# def my_decorator(func):
#     def wrapper():
#         print("Before function call")
#         func()
#         print("After function call")
#     return wrapper
#
# @my_decorator
# def say_hello():
#     print("Hello, Anand!")
#
# say_hello()

"""
Before function call
Hello, Anand!
After function call
"""


# 2. WAP to create a decorator that works with function arguments
# def smart_add(func):
#     def wrapper(a, b):
#         print("Adding:", a, "and", b)
#         return func(a, b)
#     return wrapper
#
# @smart_add
# def add(a, b):
#     return a + b
#
# print(add(5, 3))

"""
Adding: 5 and 3
8
"""


# 3. WAP to create a decorator to prevent division by zero
# def smart_divide(func):
#     def wrapper(a, b):
#         if b == 0:
#             print("Cannot divide by zero")
#             return None
#         return func(a, b)
#     return wrapper
#
# @smart_divide
# def divide(a, b):
#     return a / b
#
# print(divide(10, 2))
# print(divide(10, 0))

"""
5.0
Cannot divide by zero
None
"""


# 4. WAP to create a decorator that converts returned string to uppercase
# def upper_decorator(func):
#     def wrapper():
#         res = func()
#         return res.upper()
#     return wrapper
#
# @upper_decorator
# def greet():
#     return "hello world"
#
# print(greet())

"""
HELLO WORLD
"""


# 5. WAP to create a decorator that measures execution time of a function
# import time
#
# def timer(func):
#     def wrapper(*args, **kwargs):
#         start = time.time()
#         res = func(*args, **kwargs)
#         end = time.time()
#         print("Time taken:", round(end - start, 5), "seconds")
#         return res
#     return wrapper
#
# @timer
# def loop_test():
#     total = 0
#     for i in range(100000):
#         total += i
#     return total
#
# print(loop_test())

"""
Time taken: 0.00412 seconds
4999950000
"""
