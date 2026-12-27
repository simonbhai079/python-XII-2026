# Experiment - 4: Reversing a String
# Aim: Write a program to display the string in reverse order.

print("\t\tREVERSING A STRING")

Str = input("Enter a string: ")
print("String:", Str)

for i in range(-1, -len(Str) - 1, -1):
    print(Str[i], end="")
print()
