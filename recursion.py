# =========================================================
#                      RECURSION
# =========================================================

# ┌──► def func(n):
# │        if base_condition:   ──► stops recursion
# │            return value
# │        return func(n - 1)   ──► recursive call
# └──────────────────────────────────────────────────────


# 1. WAP to print numbers from 1 to n using recursion
# def print_nums(n):
#     if n == 0:
#         return
#     print_nums(n - 1)
#     print(n, end=" ")
#
# print_nums(5)

"""
1 2 3 4 5
"""


# 2. WAP to print numbers from n to 1 using recursion
# def print_rev(n):
#     if n == 0:
#         return
#     print(n, end=" ")
#     print_rev(n - 1)
#
# print_rev(5)

"""
5 4 3 2 1
"""


# 3. WAP to find sum of first n natural numbers using recursion
# def sum_n(n):
#     if n == 0:
#         return 0
#     return n + sum_n(n - 1)
#
# print(sum_n(5))

"""
15
"""


# 4. WAP to find factorial of a number using recursion
# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * factorial(n - 1)
#
# print(factorial(5))

"""
120
"""


# 5. WAP to find nth Fibonacci number using recursion
# def fib(n):
#     if n <= 1:
#         return n
#     return fib(n - 1) + fib(n - 2)
#
# print(fib(6))

"""
8
"""


# 6. WAP to reverse a string using recursion
# def rev_str(s):
#     if len(s) == 0:
#         return s
#     return rev_str(s[1:]) + s[0]
#
# print(rev_str("python"))

"""
nohtyp
"""


# 7. WAP to find sum of digits of a number using recursion
# def sum_digits(n):
#     if n == 0:
#         return 0
#     return (n % 10) + sum_digits(n // 10)
#
# print(sum_digits(1234))

"""
10
"""


# 8. WAP to check if a string is palindrome using recursion
# def is_palindrome(s):
#     if len(s) <= 1:
#         return True
#     if s[0] != s[-1]:
#         return False
#     return is_palindrome(s[1:-1])
#
# print(is_palindrome("madam"))

"""
True
"""
