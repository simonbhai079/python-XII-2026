# Experiment - 3: Random Module
# Aim: Write a program which adds any 5 random even numbers in a list
# that fall between the lowest and highest limits entered by the user.
# Both limits are included.

import random

print("\t\tRANDOM MODULE")

L = []
l = int(input("Enter the lowest limit: "))
h = int(input("Enter the highest limit: "))

while True:
    A = random.randrange(l, h + 1)
    if A % 2 == 0:
        L.append(A)

    if len(L) == 5:
        break

print(L)
