
#
# enumerate
#


# EXAMPLE: enumerate type
print('\n\tEXAMPLE: enumerate type\n')

l = [10, 20, 30, 40, 50]

en = enumerate(l)

print(type(en))


# EXAMPLE: enumerate - default index start
print('\n\tEXAMPLE: enumerate - default index start\n')

l = [10, 20, 30, 40, 50]
print(f'list - > {l}')

en = enumerate(l)
print(f'enumerate - > {en}')

en_list = list(en)
print(f'enumerated list - > {en_list}')



# EXAMPLE: enumerate - defined index start
print('\n\tEXAMPLE: enumerate - defined index start\n')

l = [10, 20, 30, 40, 50]
print(f'list - > {l}')

en = enumerate(l, 5)
print(f'enumerate - > {en}')

en_list = list(en)
print(f'enumerated list - > {en_list}')


# EXAMPLE: enumerate and for loop
print('\n\tEXAMPLE: enumerate and for loop\n')

l = [10, 20, 30, 40, 50]

for index, value in enumerate(l):   # unpacking
    print(f'index: {index}, value: {value}')