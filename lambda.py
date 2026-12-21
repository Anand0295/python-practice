# =========================================================
#               LAMBDA, MAP, FILTER & REDUCE
# =========================================================

# ┌──► lambda arguments: expression
# │        |-------------------------------|
# │        |  Anonymous one-line function  |
# │        |  No def keyword needed        |
# └────────|  Returns expression result    |
#          |-------------------------------|


# 1. WAP to find square of a number using lambda
# sq = lambda num: num ** 2
# print(sq(5))

"""
25
"""


# 2. WAP to add two numbers using lambda
# add = lambda a, b: a + b
# print(add(3, 4))

"""
7
"""


# 3. WAP to find the length of an integer using lambda
# length = lambda a: len(str(a))
# print(length(10000))

"""
5
"""


# 4. WAP to count decimal digits in a float number using lambda
# dec_count = lambda a: len(str(a).split(".")[1])
# print(dec_count(10.12345))

"""
5
"""


# 5. WAP to reverse a string using lambda
# rev = lambda s: s[::-1]
# print(rev("hello"))

"""
olleh
"""


# 6. WAP to square string length if even, else cube it using lambda
# check_len = lambda s: len(s) ** 2 if len(s) % 2 == 0 else len(s) ** 3
# print(check_len("hello"))

"""
125
"""


# 7. WAP to reverse a list using lambda
# rev_lst = lambda lst: lst[::-1]
# print(rev_lst([1, 2, 3, 4, 5]))

"""
[5, 4, 3, 2, 1]
"""


# 8. WAP to create a dictionary with index as key and element as value using lambda
# lst = ["a", "b", "c", "d"]
# dic = lambda d: dict(enumerate(d))
# print(dic(lst))

"""
{0: 'a', 1: 'b', 2: 'c', 3: 'd'}
"""


# 9. WAP to reverse a string if its length is even, else print as it is
# s = "hello every one"
# rev_even = lambda s: s[::-1] if len(s) % 2 == 0 else s
# print(rev_even(s))

"""
hello every one
"""


# =========================================================
#                         MAP()
# =========================================================

# map(function, iterable) -> applies function to every item


# 10. WAP to square every element in a list using map and lambda
# nums = [1, 2, 3, 4, 5]
# res = list(map(lambda x: x ** 2, nums))
# print(res)

"""
[1, 4, 9, 16, 25]
"""


# 11. WAP to convert a list of strings to uppercase using map
# words = ["python", "sql", "ml"]
# res = list(map(lambda w: w.upper(), words))
# print(res)

"""
['PYTHON', 'SQL', 'ML']
"""


# =========================================================
#                        FILTER()
# =========================================================

# filter(function, iterable) -> keeps items where function returns True


# 12. WAP to filter even numbers from a list using filter and lambda
# nums = [1, 2, 3, 4, 5, 6, 7, 8]
# res = list(filter(lambda x: x % 2 == 0, nums))
# print(res)

"""
[2, 4, 6, 8]
"""


# 13. WAP to filter words with length > 4 using filter and lambda
# words = ["cat", "apple", "dog", "banana", "kiwi"]
# res = list(filter(lambda w: len(w) > 4, words))
# print(res)

"""
['apple', 'banana']
"""


# =========================================================
#                        REDUCE()
# =========================================================

# from functools import reduce
# reduce(function, iterable) -> reduces iterable to a single value


# 14. WAP to find the sum of all elements in a list using reduce
# from functools import reduce
# nums = [1, 2, 3, 4, 5]
# total = reduce(lambda a, b: a + b, nums)
# print(total)

"""
15
"""


# 15. WAP to find the maximum element in a list using reduce
# from functools import reduce
# nums = [12, 45, 7, 89, 23]
# maximum = reduce(lambda a, b: a if a > b else b, nums)
# print(maximum)

"""
89
"""
