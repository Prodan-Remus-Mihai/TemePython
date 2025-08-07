
#
# comprehensions
#


# EXAMPLE: list comprehension
print('\n\tEXAMPLE: list comprehension\n')

numbers = [1, 2, 3, 4, 5]
sq_num = []

for number in numbers:
        sq_num.append(number ** 2)

print('\nfor loop')
print(sq_num)

sq_num_comp = [number ** 2 for number in numbers]

print('\ncomprehensions')
print(sq_num_comp)


# EXAMPLE: list comprehension with optional condition
print('\n\tEXAMPLE: list comprehension with optional condition\n')

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = []

for number in numbers:
    if number % 2 == 0:
        evens.append(number)
print('for loop')
print(evens)

evens = [number for number in numbers if number % 2 == 0]
print('\ncomprehensions')
print(evens)


# EXAMPLE: list comprehensions - nested comprehensions
print('\n\tEXAMPLE: list comprehensions - nested comprehensions\n')

# Multiplication Table (5x3)
# [[1, 2, 3], [2, 4, 6], [3, 6, 9], [4, 8, 12], [5, 10, 15]]

print('for loop')
table = []

for i in range(1, 6):
    row = []
    for j in range(1, 4):
        row.append(i * j)
    table.append(row)

print(table)

print('\ncomprehensions')
table_comp = [[i * j for j in range(1, 4)] for i in range(1, 6)]
print(table_comp)


# EXAMPLE: dictionary comprehensions
print('\n\tEXAMPLE: dictionary comprehensions\n')

# create dict with words longer than 5 chars

words = ["apple", "banana", "cherry", "strawberry", "kiwi"]

print('\nfor loop')

lengths = {}
for word in words:
    if len(word) > 5:
        lengths[word] = len(word)
print(lengths)

print('\ncomprehensions')
lengths_comp = {word: len(word) for word in words if len(word) > 5}
print(lengths_comp)


# EXAMPLE: set comprehensions
print('\n\tEXAMPLE: set comprehensions\n')

# Remove Vowels from a String

text = "education"
vowels = {'a', 'e', 'i', 'o', 'u'}

print('\nfor loop')

consonant = set()

for char in text:
    if char not in vowels:
        consonant.add(char)
print(consonant)

print('\ncomprehensions')
consonants_comp = {ch for ch in text if ch not in vowels}
print(consonants_comp)