
#
# range
#


# EXAMPLE: define range
print('\n\tEXAMPLE: define range\n')

r = range(10)

a = range(10, 20)

b = range(10, 20, 2)

print(r)
print(a)
print(b)


# EXAMPLE: convert range to list
print('\n\tEXAMPLE: convert range to list\n')

l = list(range(10))
print(f'{range(10)}     ->  {l}')

l = list(range(10, 20))
print(f'{range(10, 20)}    ->  {l}')

l = list(range(10, 20, 2))
print(f'{range(10, 20, 2)} ->  {l}')



# EXAMPLE: convert range to tuple
print('\n\tEXAMPLE: convert range to tuple\n')

t = tuple(range(10))
print(f'{range(10)}     ->  {t}')

t = tuple(range(10, 20))
print(f'{range(10, 20)}    ->  {t}')

t = tuple(range(10, 20, 2))
print(f'{range(10, 20, 2)} ->  {t}')



# EXAMPLE: negative step range
print('\n\tEXAMPLE: negative step range\n')

t = list(range(10, 0, -2))
print(f'{range(10, 0, -2)} ->  {t}')
