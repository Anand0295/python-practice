# =========================================================
#                 REGULAR EXPRESSIONS (re)
# =========================================================

# Common functions in `re` module:
# re.findall(pattern, text) -> returns list of all matches
# re.search(pattern, text)  -> returns first match object
# re.sub(pattern, repl, text) -> replaces matches
# re.split(pattern, text)   -> splits text by pattern


# 1. WAP to find all digits in a string
# import re
# text = "Order 123 has 4 items costing 500 rupees"
# digits = re.findall(r"\d+", text)
# print(digits)

"""
['123', '4', '500']
"""


# 2. WAP to find all words starting with a capital letter
# import re
# text = "Anand is learning Python and SQL in India"
# caps = re.findall(r"\b[A-Z][a-z]*\b", text)
# print(caps)

"""
['Anand', 'Python', 'SQL', 'India']
"""


# 3. WAP to validate a simple email format
# import re
# email = "anand123@gmail.com"
# pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
# if re.match(pattern, email):
#     print("Valid email")
# else:
#     print("Invalid email")

"""
Valid email
"""


# 4. WAP to replace all spaces with underscores using re.sub()
# import re
# text = "hello world python"
# res = re.sub(r"\s+", "_", text)
# print(res)

"""
hello_world_python
"""


# 5. WAP to remove all punctuation from a string using re.sub()
# import re
# text = "Hello, World! How are you?"
# clean = re.sub(r"[^\w\s]", "", text)
# print(clean)

"""
Hello World How are you
"""
