# =========================================================
#                    FILE HANDLING
# =========================================================

# Modes:
# "r" -> Read (default, error if file not found)
# "w" -> Write (creates new file or overwrites existing)
# "a" -> Append (adds to end of file)
# "x" -> Create (error if file already exists)


# 1. WAP to write text into a file using with open()
# with open("sample.txt", "w") as f:
#     f.write("Hello Python!\n")
#     f.write("Learning file handling.\n")

"""
Creates sample.txt with 2 lines of text
"""


# 2. WAP to read entire content of a file
# with open("sample.txt", "r") as f:
#     data = f.read()
#     print(data)

"""
Hello Python!
Learning file handling.
"""


# 3. WAP to read a file line by line
# with open("sample.txt", "r") as f:
#     for line in f:
#         print(line.strip())

"""
Hello Python!
Learning file handling.
"""


# 4. WAP to append a new line to an existing file
# with open("sample.txt", "a") as f:
#     f.write("Appended line.\n")

"""
Adds 'Appended line.' at the end of sample.txt
"""


# 5. WAP to count number of lines and words in a file
# with open("sample.txt", "r") as f:
#     lines = f.readlines()
#     print("Total lines:", len(lines))
#     words = sum(len(line.split()) for line in lines)
#     print("Total words:", words)

"""
Total lines: 3
Total words: 7
"""
