
#
# dictionary
#


# EXAMPLE: hashable objects
print('\n\tEXAMPLE: hashable objects\n')

print(f'has(101)              -> { hash(101) }')
print(f'has(1.1)              -> { hash(1.1) }')
print(f'has(\'abcd\')         -> { hash('abcd') }')
print(f'has((10, 20, 30, 40)) -> { hash((10, 20, 30, 40)) }')


# EXAMPLE: define a dictionary
print('\n\tEXAMPLE: define a dictionary\n')

a = dict() # empty dict
b = {} # empty dict

c = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50} # int as a key
d = {'a': 1, 'b': 2, 'c': 3} # string as a key
e = {(0,0): 'start', (1,0): 'x', (0,1): 'y'} # tuple as a key
f = dict(a = 1, b = 2, c = 3, d = 4, e = 5)

print(a)
print(b)
print(c)
print(d)
print(f)


# EXAMPLE: check type
print('\n\tEXAMPLE: check type\n')

d = {'a': 1, 'b': 2, 'c': 3}

print(d, type(d) )


# EXAMPLE: access dictionary values
print('\n\tEXAMPLE: access dictionary values\n')

a = {
    'first_name': "John",
    'last_name': "Doe",
    'email': "john.doe@eunet.yu",
    'year_born': 1980
}

print(a)
print( a['first_name'] )
print( a['last_name'] )
print( a['email'] )
print( a['year_born'] )



# EXAMPLE: change pair value
print('\n\tEXAMPLE: change pair value\n')

a = {'first_name': "John", 'last_name': "Doe", 'email': 'john.doe@eunet.yu', 'year_born': 1980}
print(a)

a['email'] = 'john.doe@gmail.com'
print(a)


# EXAMPLE: add new key:value pair
print('\n\tEXAMPLE: add new key:value pair\n')

a = {'first_name': "John", 'last_name': "Doe", 'email': 'john.doe@eunet.yu', 'year_born': 1980}
print(a)

a['city'] = 'Belgrade'
print(a)


# EXAMPLE: dictionary is mutable
print('\n\tEXAMPLE: dictionary is mutable\n')

a = {'first_name': "John", 'last_name': "Doe", 'email': 'john.doe@eunet.yu', 'year_born': 1980}
print(a)
print(id(a))

a['email'] = 'john.doe@gmail.com'
a['city'] = 'Belgrade'
print(a)
print(id(a))


# EXAMPLE: delete an element
print('\n\tEXAMPLE: delete an element\n')

a = {'first_name': "John", 'last_name': "Doe", 'email': 'john.doe@eunet.yu', 'year_born': 1980}
print(a)

del a['year_born']
print(a)


# EXAMPLE: iterate over a dictionary - default
print('\n\tEXAMPLE: iterate over a dictionary - default\n')

data = {'first_name': "John", 'last_name': "Doe", 'email': 'john.doe@eunet.yu', 'year_born': 1980}
print(data)

for key in data:
    print(key)


# EXAMPLE: iterate over a dictionary - keys()
print('\n\tEXAMPLE: iterate over a dictionary - keys()\n')

data = {'first_name': "John", 'last_name': "Doe", 'email': 'john.doe@eunet.yu', 'year_born': 1980}
print(data)

for key in data.keys():
    print(key)


# EXAMPLE: iterate over a dictionary values
print('\n\tEXAMPLE: iterate over a dictionary values\n')

data = {'first_name': "John", 'last_name': "Doe", 'email': 'john.doe@eunet.yu', 'year_born': 1980}
print(data)

for value in data.values():
    print(value)


# EXAMPLE: iterate over key:value pair
print('\n\tEXAMPLE: iterate over key:value pair\n')

data = {'first_name': "John", 'last_name': "Doe", 'email': 'john.doe@eunet.yu', 'year_born': 1980}
print(data)

for key, value in data.items():   # unpacking
    print(f'{key} : {value}')


# EXAMPLE: order of pairs
print('\n\tEXAMPLE: order of insertion\n')

data = {0: 0.0, 1: 1.0, 2: 2.0}
print(data)

for key,value in data.items():
    print(f'{key} : {value}')


# EXAMPLE: membership testing
print('\n\tEXAMPLE: membership testing\n')

data = {'first_name': "John", 'last_name': "Doe", 'email': 'john.doe@eunet.yu', 'year_born': 1980}
print(data)

print(f'email in data -> { 'email' in data }' )
print(f'city in data  -> { 'city' in data }' )



# EXAMPLE: fromkeys()
print('\n\tEXAMPLE: assign same value to different keys - fromkeys()\n')

d = dict.fromkeys([0, 1, 2], True)
print(d)

d = dict.fromkeys('abcd', 100)
print(d)


# EXAMPLE: commonly used methods - get()
print('\n\tEXAMPLE: commonly used methods - get()\n')

d = {0: 'a', 1: 'b', 2: 'c'}
print(d)

print(f'd.get(2) -> {d.get(2)}')
print(f'd.get(3) -> {d.get(3)}') # key doesn't exist default to None
print(f'd.get(3, "There is no key") -> {d.get(3, "There is no key")}')



# EXAMPLE: commonly used methods - update() - different keys
print('\n\tEXAMPLE: commonly used methods - update() - different keys\n')

d1 = {0: 'a', 1: 'b', 2: 'c'}
d2 = {3: 'd', 4: 'e', 5: 'f'}

print('Before d1.update(d2)')
print(d1)
print(d2)

d1.update(d2)

print('\nAfter d1.update(d2)')
print(d1)
print(d2)



# EXAMPLE: commonly used methods - update() - same keys
print('\n\tEXAMPLE: commonly used methods - update() - same keys')

d1 = {0: 'a', 1: 'b', 2: 'c'}
d2 = {1: 'd', 2: 'e', 5: 'f'}

print('Before d1.update(d2)')
print(d1)
print(d2)

d1.update(d2)

print('\nAfter d1.update(d2)')
print(d1)
print(d2)



# EXAMPLE: dict length
print('\n\tEXAMPLE: dict length - len()\n')

d = {0: 'a', 1: 'b', 2: 'c'}
print(d)
print( len(d) )


# FOLLOWING EXAMPLES ARE EXPECTED TO FAIL


# EXAMPLE: unhashable objects
print('\n\tEXAMPLE: unhashable objects')

print( hash([3, 4]) )
print( hash( (1, 2, [3, 4]) ) )



# EXAMPLE: define a dictionary - use unsupported key type
print('\n\tEXAMPLE: define a dictionary - use unsupported key type')

a = {[1, 2, 3]: 'True'}

print(a)




# EXAMPLE: access element using unexisting key
print('\n\tEXAMPLE: access element using unexisting key')

d = {'first_name': "John", 'last_name': "Doe", 'email': 'john.doe@eunet.yu', 'year_born': 1980}

print(a['city'])