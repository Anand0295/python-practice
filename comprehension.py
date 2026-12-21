# =========================================================
#                   LIST COMPREHENSION
# =========================================================

# ┌──► [expression for item in iterable]
# │        |-------------------------------|
# │        |  Shorter syntax to create     |
# │        |  a new list from an iterable  |
# └────────|  in a single line             |
#          |-------------------------------|


# =========================================================
# SYNTAX PATTERNS
# =========================================================

# 1. No condition:
#    [expression for i in iterable]
#
# 2. Only if condition:
#    [expression for i in iterable if condition]
#
# 3. Both if and else condition:
#    [exp1 if condition else exp2 for i in iterable]


# 1. WAP to create a list of squares from an existing list
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# res = [i ** 2 for i in lst]
# print(res)

"""
[1, 4, 9, 16, 25, 36, 49, 64, 81]
"""


# 2. WAP to create a list of squares only if the element is even
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# res = [i ** 2 for i in lst if i % 2 == 0]
# print(res)

"""
[4, 16, 36, 64]
"""


# 3. WAP to create a list of elements divisible by 5
# lst = [10, 15, 25, 32, 21, 18]
# res = [i for i in lst if i % 5 == 0]
# print(res)

"""
[10, 15, 25]
"""


# 4. WAP to square even numbers and cube odd numbers in a list
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# res = [i ** 2 if i % 2 == 0 else i ** 3 for i in lst]
# print(res)

"""
[1, 4, 27, 16, 125, 36, 343, 64, 729, 100]
"""


# 5. WAP to extract words starting with a vowel from a list
# words = ["apple", "banana", "orange", "grape", "umbrella"]
# res = [w for w in words if w[0].lower() in "aeiou"]
# print(res)

"""
['apple', 'orange', 'umbrella']
"""


# 6. WAP to convert all strings in a list to uppercase
# words = ["python", "java", "sql"]
# res = [w.upper() for w in words]
# print(res)

"""
['PYTHON', 'JAVA', 'SQL']
"""


# 7. WAP to create a list of (number, square) tuples from 1 to 5
# res = [(i, i ** 2) for i in range(1, 6)]
# print(res)

"""
[(1, 1), (2, 4), (3, 9), (4, 16), (5, 25)]
"""


# 8. WAP to flatten a 2D list using nested list comprehension
# matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# res = [num for row in matrix for num in row]
# print(res)

"""
[1, 2, 3, 4, 5, 6, 7, 8, 9]
"""


# =========================================================
#                DICTIONARY COMPREHENSION
# =========================================================

# {key_exp: val_exp for item in iterable}
# {key_exp: val_exp for item in iterable if condition}


# 9. WAP to create a dictionary of numbers and their squares (1 to 5)
# res = {i: i ** 2 for i in range(1, 6)}
# print(res)

"""
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
"""


# 10. WAP to create a dictionary from a list with index as key and element as value
# lst = ["apple", "banana", "cherry"]
# res = {i: lst[i] for i in range(len(lst))}
# print(res)

"""
{0: 'apple', 1: 'banana', 2: 'cherry'}
"""


# 11. WAP to create a dictionary of word and its length for words with length > 4
# words = ["cat", "apple", "dog", "banana", "kiwi"]
# res = {w: len(w) for w in words if len(w) > 4}
# print(res)

"""
{'apple': 5, 'banana': 6}
"""


# 12. WAP to label numbers from 1 to 5 as "even" or "odd" in a dictionary
# res = {i: ("even" if i % 2 == 0 else "odd") for i in range(1, 6)}
# print(res)

"""
{1: 'odd', 2: 'even', 3: 'odd', 4: 'even', 5: 'odd'}
"""


# =========================================================
#                   SET COMPREHENSION
# =========================================================

# {expression for item in iterable}


# 13. WAP to create a set of squares from a list with duplicates
# lst = [1, 2, 2, 3, 4, 4, 5]
# res = {i ** 2 for i in lst}
# print(res)

"""
{1, 4, 9, 16, 25}
"""


# 14. WAP to extract unique vowels present in a string
# s = "hello world programming"
# res = {ch for ch in s.lower() if ch in "aeiou"}
# print(res)

"""
{'e', 'o', 'a', 'i'}
"""
