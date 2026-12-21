# =========================================================
#                 TYPES OF ARGUMENTS
# =========================================================

# 1. Positional Arguments
# 2. Keyword Arguments
# 3. Default Arguments
# 4. Variable-Length Positional (*args)
# 5. Variable-Length Keyword (**kwargs)


# 1. Positional Arguments
# def greet(name, age):
#     print("Name:", name, "Age:", age)
#
# greet("Anand", 22)

"""
Name: Anand Age: 22
"""


# 2. Keyword Arguments
# def greet(name, age):
#     print("Name:", name, "Age:", age)
#
# greet(age=22, name="Anand")

"""
Name: Anand Age: 22
"""


# 3. Default Arguments
# def greet(name, country="India"):
#     print(name, "is from", country)
#
# greet("Anand")
# greet("John", "USA")

"""
Anand is from India
John is from USA
"""


# 4. Variable-Length Positional Arguments (*args)
# def total_sum(*args):
#     return sum(args)
#
# print(total_sum(1, 2, 3))
# print(total_sum(10, 20, 30, 40))

"""
6
100
"""


# 5. Variable-Length Keyword Arguments (**kwargs)
# def student_info(**kwargs):
#     for k, v in kwargs.items():
#         print(k, ":", v)
#
# student_info(name="Anand", course="Python", city="Hyderabad")

"""
name : Anand
course : Python
city : Hyderabad
"""
