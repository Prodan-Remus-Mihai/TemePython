
#
# set
#


# EXAMPLE: define a set
print('\n\tEXAMPLE: define a set\n')

s1 = set()                              # empty set
s2 = {1, 2, 'a', True, (10, 20, 30)}    # set using hashable elements
s3 = set(range(10))                     # set function with an iterable argument - range
s4 = set('qwerty')                      # set function with an iterable argument - string

print(s1)
print(s2)
print(s3)
print(s4)



# EXAMPLE: check type
print('\n\tEXAMPLE: check type\n')

s = {1, 2, 'a', True, (10, 20, 30)}

print(s, type(s) )


# EXAMPLE: sets are unordered
print('\n\tEXAMPLE: sets are unordered\n')

sequence = 'qwerty'
s = set(sequence)

print(sequence)
print(s)


# EXAMPLE: sets have unique elements
print('\n\tEXAMPLE: sets have unique elements\n')

sequence1 = 'qqwweerrttyy'
sequence2 = 1, 1, 1, 2, 3, 3, 2, 1, 2

s1 = set('qqwweerrttyy')
s2 = {1, 1, 1, 2, 3, 3, 2, 1, 2}

print(f'Set from {sequence1} is:')
print(s1)
print(f'Set from {sequence2} is:')
print(s2)


# EXAMPLE: iterate over set
print('\n\tEXAMPLE: iterate over set\n')

s = {1, 2, 'a', True, (10, 20, 30)}
print(s)

for element in s:
    print(element)


# EXAMPLE: add new element
print('\n\tEXAMPLE: add new element\n')

s = {1, 2, 'a'}
print(s)

s.add('b')
print(s)


# EXAMPLE: remove element
print('\n\tEXAMPLE: remove element\n')

s = {1, 2, 'a', True, (10, 20, 30)}
print(s)

s.remove(True)
print(s)


# EXAMPLE: remove element - element not found, no error
print('\n\tEXAMPLE: remove element - element not found, no error\n')

s = {1, 2, 'a'}
print(s)

print('removing element 0')
s.discard(0)
print(s)


# EXAMPLE: sets are mutable
print('\n\tEXAMPLE: sets are mutable\n')

s = {1, 2, 'a'}
print(s, id(s))

s.add('b')
print(s, id(s))


# EXAMPLE: remove all elements - clear()
print('\nEXAMPLE: remove all elements - clear()\n')

s = {1, 2, 'a'}
print('Before clear()', s)

s.clear()
print('After clear()', s)


# EXAMPLE: copy set - shallow copy - copy()
print('\n\tEXAMPLE: copy set - shallow copy - copy()\n')

s = {1, 2, 'a'}
print('Before copy()', s)

new_s = s.copy()
print('After copy()', new_s)


# EXAMPLE: set length - len()
print('\n\tEXAMPLE: set length - len()\n')

s = {1, 2, 'a'}
print(s)
print( len(s) )



# EXAMPLE: set operators - isdisjoint()
print('\n\tEXAMPLE: set operators - isdisjoint()\n')

s1 = {1, 2, 'a'}
s2 = {'b', 'c'}
s3 = {True, False, 2}


print(f's1 = {s1}')
print(f's2 = {s2}')
print(f's3 = {s3}')

print('\n')
print( f's1 isdisjoint s2 : {s1.isdisjoint(s2)}')
print( f's1 isdisjoint s3 : {s1.isdisjoint(s3)}')



# EXAMPLE: set operators - issubset() <=
print('\n\tEXAMPLE: set operators - issubset() <=\n')

s1 = {1, 2}
s2 = {1, 2, 'a'}
s3 = {1, 2}


print(f's1 = {s1}')
print(f's2 = {s2}')
print(f's3 = {s3}')

print('\n')
print( f's1 issubset s2 : {s1.issubset(s2)}')
print( f's1   < =    s2 : {s1 <= s2}')

print( f's1 issubset s3 : {s1.issubset(s3)}')
print( f's1   < =    s3 : {s1 <= s3}')



# EXAMPLE: set operators - proper subset <
print('\n\tEXAMPLE: set operators - proper subset <\n')

s1 = {1, 2}
s2 = {1, 2, 'a'}
s3 = {1, 2}


print(f's1 = {s1}')
print(f's2 = {s2}')
print(f's3 = {s3}')

print('\n')
print( f's1  <  s2 : {s1 < s2}')

print( f's1  <  s3 : {s1 < s3}')



# EXAMPLE: set operators - issuperset() >=
print('\n\tEXAMPLE: set operators - issuperset() >=\n')

s1 = {1, 2, 'a'}
s2 = {1, 2}
s3 = {1, 2, 'a'}


print(f's1 = {s1}')
print(f's2 = {s2}')
print(f's3 = {s3}')

print('\n')
print( f's1 issuperset s2 : {s1.issuperset(s2)}')
print( f's1   > =      s2 : {s1 >= s2}')

print( f's1 issuperset s3 : {s1.issuperset(s3)}')
print( f's1   > =      s3 : {s1 >= s3}')



# EXAMPLE: set operators - proper superset >
print('\n\tEXAMPLE: set operators - proper superset >\n')

s1 = {1, 2, 'a'}
s2 = {1, 2}
s3 = {1, 2, 'a'}


print(f's1 = {s1}')
print(f's2 = {s2}')
print(f's3 = {s3}')

print('\n')
print( f's1  >  s2 : {s1 > s2}')

print( f's1  >  s3 : {s1 > s3}')



# EXAMPLE: set operators - union |
print('\n\tEXAMPLE: set operators - union |\n')

s1 = {1, 2, 'a'}
s2 = {1, 2, 'a', 'b', 'c'}


print(f's1 = {s1}')
print(f's2 = {s2}')

print('\n')
print( f's1     |   s2 : {s1 | s2}')
print( f's1  union  s2 : {s1.union(s2)}')



# EXAMPLE: set operators - intersection &
print('\n\tEXAMPLE: set operators - intersection &\n')

s1 = {1, 2, 'a'}
s2 = {1, 2}
s3 = {'b', 'c'}


print(f's1 = {s1}')
print(f's2 = {s2}')
print(f's3 = {s3}')

print('\n')
print( f's1         &      s2 : {s1 & s2}')
print( f's1  intersection  s2 : {s1.intersection(s2)}')
print('\n')
print( f's1         &      s3 : {s1 & s3}')
print( f's1  intersection  s3 : {s1.intersection(s3)}')



# EXAMPLE: set operators - difference -
print('\n\tEXAMPLE: set operators - difference -\n')

s1 = {1, 2, 'a'}
s2 = {1, 2, 'b', 'c'}


print(f's1 = {s1}')
print(f's2 = {s2}')

print('\n')
print( f's1       -      s2 : {s1 - s2}')
print( f's1  difference  s2 : {s1.difference(s2)}')


# EXAMPLE: set operators - symmetric_difference ^
print('\n\tEXAMPLE: set operators - symmetric_difference ^\n')

s1 = {1, 2, 'a'}
s2 = {1, 2, 'b', 'c'}


print(f's1 = {s1}')
print(f's2 = {s2}')

print('\n')
print( f's1          ^             s2 : {s1 ^ s2}')
print( f's1  symmetric_difference  s2 : {s1.symmetric_difference(s2)}')


# FOLLOWING ELEMENTS ARE EXPECTED TO FAIL


# EXAMPLE: set with unhashable elements is not possible
print('\n\tEXAMPLE: set with unhashable elements is not possible\n')

s1 = {1, 2, 'a', True, [10, 20, 30]}

print(s1)



# EXAMPLE: remove element - element not found, raise an error
print('\n\tEXAMPLE: remove element - element not found, raise an error\n')

s = {1, 2, 'a'}

s.remove(0)
print(s)