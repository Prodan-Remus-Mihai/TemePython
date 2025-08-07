####################################
############## Task 1 ##############
####################################

data = [ (100, 'USD', 'EUR', 0.83),
         (100, 'USD', 'CAD', 1.27),
         (100,'CAD','EUR',0.65)
         ]
# for tuple in data:
#     print(tuple[0], tuple[1], "=", tuple[2], 100 * tuple[3])

for amount, src, target, rate in data:
    converted = amount * rate
    print(f"{amount} {src} = {converted:.2f} {target}")

####################################
############## Task 2 ##############
####################################

sum = 0
for i in range(100):
    if i % 2 == 0:
        sum += i
print(sum)

####################################
############## Task 3 ##############
####################################

secret_number = 13

guessed_number = input("Guess a number between 0 and 30: ")

while int(guessed_number) != secret_number:
    print(f"Wrong, the number is {"higher" if int(guessed_number) < secret_number else "lower"}")
    guessed_number = input("Guess again a number between 0 and 30: ")

print("You guessed it!")

####################################
############## Task 4 ##############
####################################

fruits = ['apple','banana','cherry','date']

for idx, fruit in enumerate(fruits, start=1):
    print(f"{idx}: {fruit} ({len(fruit)} letters)")

####################################
############## Task 5 ##############
####################################

data = [
    ['2021-01-01', 20, 10],
    ['2021-01-02', 20, 18],
    ['2021-01-03', 10, 10],
    ['2021-01-04', 102, 100],
    ['2021-01-05', 45, 25]
]

for entry in data:
    entry.insert(1,entry[1]-entry[2])

max_diff = -1
max_date = ""

for row in data:
    if row[1] > max_diff:
        max_diff = row[1]
        max_date = row[0]

print(f"Largest difference was on: {max_date}")