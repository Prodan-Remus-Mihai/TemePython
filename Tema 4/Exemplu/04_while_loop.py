
#
# while loop
#


# EXAMPLE: while loop
print('\n\t# EXAMPLE: while loop\n')

x = 0
while x < 10:
    print(x)
    x += 1



# EXAMPLE: while loop - code block never executed
print('\n\tEXAMPLE: while loop - code block never executed\n')

x = 0
while x < 0:
    print('I\'m inside while loop!')
    x +=1

print('I\'m outside while loop!')


# EXAMPLE: infinite while loop
#

# Uncomment lines 33 - 38 to run this infinite loop

# print('\n\tEXAMPLE: infinite while loop\n')
#
# x = True
# while x:
#     print('This is an infinite loop!')
#     print('Stop file execution to exit this loop!')


# EXAMPLE: remove elements from the list one by one
print('\n\tEXAMPLE: remove elements from the list one by one\n')

data = [10, 20, 30, 40, 50]
print(f'{data}\n')

while len(data) > 0:
    removed = data.pop()
    print(f'removing: {removed}')

print(data)


# EXAMPLE: break
print('\n\tEXAMPLE: break\n')

username = 'admin'
password = 'password'

while True:

    username_guess = input('Enter username: ')
    password_guess = input('Enter password: ')

    if username_guess == username and password_guess == password:
        print(f'Welcome back! {username}')
        break

    print('Invalid username or password, try again.')


# EXAMPLE: while - else
print('\n\tEXAMPLE: while - else\n')

username = 'admin'
password = 'password'
number_of_guesses = 3

while number_of_guesses > 0:

    username_guess = input('Enter username: ')
    password_guess = input('Enter password: ')

    if username_guess == username and password_guess == password:
        print(f'Welcome back! {username}')
        break

    print('Invalid username or password, try again.')
    number_of_guesses -= 1
else:
    print('You have reached the maximum number of guesses! Try again tomorrow.')