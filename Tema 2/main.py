####################################
############## Task 1 ##############
####################################

a = 10
print(f"Original a: {a}, id: {id(a)}")

a += 5
print(f"Modified a: {a}, id: {id(a)}")

b = 3.14
print(f"Original b: {b}, id: {id(b)}")

b *= 2
print(f"Modified b: {b}, id: {id(b)}")

# ####################################
# ############## Task 2 ##############
# ####################################
#
# year = input("Enter your desired year: ")
# if int(year) % 4 == 0:
#     print("This is a leap year")
# else:
#     print("This isn't a leap year")
#
# ####################################
# ############## Task 3 ##############
# ####################################
#
# number = input("Enter a number: ")
# print("Positive") if int(number) >= 0 else print("Negative")

####################################
############## Task 4 ##############
####################################

x = 5
y = 0
z = -3

if x > 0 and y > 0 and z > 0:
    print("All numbers are greater than 0")
else:
    print("Not all numbers are greater than 0")

if x == 0  or y == 0 or z == 0:
    print("A number is 0")
else:
    print("No numbers are 0")

if not(x < 0 or y < 0 or z < 0):
    print("All numbers are positive")
else:
    print("At least a number is negative")

####################################
############## Task 5 ##############
####################################

x = 100
y = -30
z = 0

# Convert to float
print(float(x), float(y), float(z))

# Convert to bool
print(bool(x), bool(y), bool(z))  # Only 0 becomes False

# Convert to int
print(int(3.14), int(True), int(False))  # True → 1, False → 0

# Identity checks
a = 100
b = float(100)
c = bool(100)

print("a == b:", a == b)       # True (values equal)
print("a is b:", a is b)       # False (different types)
print("id(a):", id(a))
print("id(b):", id(b))
print("type(a):", type(a))
print("type(b):", type(b))