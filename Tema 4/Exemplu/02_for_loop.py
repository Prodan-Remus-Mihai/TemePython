
#
# for loop
#


# EXAMPLE: loop over range
print('\n\tEXAMPLE: loop over range\n')

for i in range(10):
    print(i)



# EXAMPLE: loop over a list
print('\n\tEXAMPLE: loop over a list\n')

for i in [True, False, 10, 20, '1bc']:
    print(i)


# EXAMPLE: loop over a string
print('\n\tEXAMPLE: loop over a string\n')

for i in 'abcd':
    print(i)


# EXAMPLE: loop over a tuple
print('\n\tEXAMPLE: loop over a tuple\n')

for i in (True, False, 10, 20, '1bc'):
    print(i)


# EXAMPLE: nested for loops
print('\n\tEXAMPLE: nested loops\n')

m = 5
n = 5

for row in range(m):
    for col in range(n):
        print(f'{row} x {col} = {row * col}')
    print('-' * 15)


# EXAMPLE: continue
print('\n\tEXAMPLE: continue\n')

print('skip even numbers\n')

for x in range(1, 20):
    if x % 2 == 0:
        continue
    print(x)



# EXAMPLE: break
print('\n\tEXAMPLE: break\n')

for x in range(20):
    print('looking for an element with value 13...')
    if x == 13:
        print(f'\tfound 13.')
        break
    print(f'\tnot found, element has value {x}.')




# EXAMPLE: for-else
print('\n\tEXAMPLE: for-else\n')

number = 21

for x in range(20):
    print(f'looking for a number {number}')
    if x == number:
        print(f'\tnumber found!')
        break
    print(f'\tfound {x}, continue searching.')
else:
    print(f'Given range does not have number {number}.')
