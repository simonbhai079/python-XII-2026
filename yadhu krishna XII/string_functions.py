# Experiment - 2: String Functions
# Aim: To write a Python program for implementing string functions.

print("\t\tSTRING FUNCTIONS")

while True:
    ch = input("Enter a string: ")

    if ch.isalpha():
        print(ch, "is an alphabet")
    elif ch.isdigit():
        print(ch, "is a digit")
    elif ch.isalnum():
        print(ch, "is a combination of alphabets and digits")
    else:
        print(ch, "is a special character")

    C = input("Do you want to enter more (Y/N)? ")
    if C == "N":
        break
