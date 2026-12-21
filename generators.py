# =========================================================
#                      GENERATORS
# =========================================================

# ┌──► def generator_name(args):
# │        |-------------------------------|
# │        |  Generates values one at a    |
# │        |  time without storing all     |
# │        |  of them in memory            |
# └────────|  yield value                  |
#          |-------------------------------|

# Note:
# - Normal functions use `return` (stops the function completely).
# - Generators use `yield` (pauses and remembers state for next value).


# 1. WAP to create a generator that yields even numbers from a list
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# def even_nums(a):
#     for i in a:
#         if i % 2 == 0:
#             yield i
#
# print(list(even_nums(lst)))

"""
[2, 4, 6, 8]
"""


# 2. WAP to yield square and cube of a given number
# def sq_cu(n):
#     yield n ** 2
#     yield n ** 3
#
# print(list(sq_cu(5)))

"""
[25, 125]
"""


# 3. WAP to generate even numbers from 1 to 20
# def even_range():
#     for i in range(1, 21):
#         if i % 2 == 0:
#             yield i
#
# print(list(even_range()))

"""
[2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
"""


# 4. WAP to yield elements starting with vowels from a list
# lst = ["Instagram", "Apple", "Facebook", "Whatsapp", "Twitter", "umbrella"]
# def starts_with_vowel(a):
#     for i in a:
#         if i[0].lower() in "aeiou":
#             yield i
#
# print(list(starts_with_vowel(lst)))

"""
['Instagram', 'Apple', 'umbrella']
"""


# 5. WAP to yield a tuple of (word, reversed_word) for each word in a list
# lst = ["Instagram", "Apple", "Facebook"]
# def word_reverse_pair(a):
#     for i in a:
#         yield (i, i[::-1])
#
# print(list(word_reverse_pair(lst)))

"""
[('Instagram', 'margatsnI'), ('Apple', 'elppA'), ('Facebook', 'koobecaF')]
"""


# 6. WAP to demonstrate next() on a generator
# def count_up(n):
#     for i in range(1, n + 1):
#         yield i
#
# gen = count_up(3)
# print(next(gen))
# print(next(gen))
# print(next(gen))

"""
1
2
3
"""


# 7. WAP to generate Fibonacci numbers up to n terms using a generator
# def fib(n):
#     a, b = 0, 1
#     for _ in range(n):
#         yield a
#         a, b = b, a + b
#
# print(list(fib(7)))

"""
[0, 1, 1, 2, 3, 5, 8]
"""


# 8. WAP to create a generator expression for squares of 1 to 5
# gen = (i ** 2 for i in range(1, 6))
# print(list(gen))

"""
[1, 4, 9, 16, 25]
"""
