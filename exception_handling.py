# =========================================================
#                  EXCEPTION HANDLING
# =========================================================

# ┌──► try:
# │        # risky code that might raise an error
# │    except SomeError:
# │        # runs if error occurs
# │    else:
# │        # runs if NO error occurs
# │    finally:
# └────    # always runs (cleanup)


# 1. WAP to handle ZeroDivisionError
# try:
#     a = int(input("Enter numerator: "))
#     b = int(input("Enter denominator: "))
#     print("Result:", a / b)
# except ZeroDivisionError:
#     print("Error: Cannot divide by zero!")

"""
Enter numerator: 10
Enter denominator: 0
Error: Cannot divide by zero!
"""


# 2. WAP to handle multiple exceptions (ValueError, ZeroDivisionError)
# try:
#     num = int(input("Enter a number: "))
#     print(100 / num)
# except ValueError:
#     print("Please enter a valid integer.")
# except ZeroDivisionError:
#     print("Number cannot be zero.")

"""
Enter a number: abc
Please enter a valid integer.
"""


# 3. WAP to demonstrate try-except-else-finally
# try:
#     x = 10 / 2
# except ZeroDivisionError:
#     print("Division failed")
# else:
#     print("Division succeeded:", x)
# finally:
#     print("Execution finished")

"""
Division succeeded: 5.0
Execution finished
"""


# 4. WAP to raise a custom exception using raise
# def check_age(age):
#     if age < 18:
#         raise ValueError("Age must be 18 or above")
#     print("Access granted")
#
# try:
#     check_age(15)
# except ValueError as e:
#     print("Caught:", e)

"""
Caught: Age must be 18 or above
"""
