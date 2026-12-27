# Experiment - 5: Creating Dictionary from List
# Aim: Write a Python program to pass a dictionary to a function
# with a list of elements as keys and their frequency of occurrence
# as values, and return the dictionary.

def frequency_count(list1, dct):
    for i in list1:
        if i not in dct:
            dct[i] = 1
        else:
            dct[i] += 1
    return dct


list1 = [4, 5, 6, 5, 10, 6, 5, 5, 40, 30, 2, 4]
d = {}

frequency_count(list1, d)
print(d)
