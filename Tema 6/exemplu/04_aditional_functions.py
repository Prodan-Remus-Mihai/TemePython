
#
# sorted(), max(), min(), zip()
#


# EXAMPLE: sorted() - default ascending order
print('\n\tEXAMPLE: sorted() - default ascending order\n')

unsorted_list = [100, 20, 30, 8373, 909.99, 14]
sorted_list = sorted(unsorted_list)

print(f'Original - > {unsorted_list}')
print(f'Sorted - > {sorted_list}')


# EXAMPLE: sorted() - descending order
print('\n\tEXAMPLE: sorted() - descending order\n')

unsorted_list = [100, 20, 30, 8373, 909.99, 14]
sorted_list = sorted(unsorted_list, reverse=True)

print(f'Original - > {unsorted_list}')
print(f'Sorted - > {sorted_list}')


# EXAMPLE: sorted() - original iterable is not mutated
print('\n\tEXAMPLE: sorted() - original iterable is not mutated\n')

unsorted_string = 'AjdUlsUIU'
sorted_string = sorted(unsorted_string)

print(unsorted_string, id(unsorted_string))
print(sorted_string, id(sorted_list))


# EXAMPLE: sorted() - result is always list type
print('\n\tEXAMPLE: sorted() - result is always list type\n')

unsorted_tuple = (56, 324, 34, 231, 0 , -9, 78)
sorted_tuple = sorted(unsorted_tuple)

print(unsorted_tuple, type(unsorted_tuple))
print(sorted_tuple, type(sorted_tuple))


# EXAMPLE: min()/max()
print('\n\tEXAMPLE: min()/max()\n')

l = [100, 20, 30, 8373, 909.99, 14]

print(f'min element is {min(l)}, max element is {max(l)}')


# EXAMPLE: zip() - iterate over equal iterables
print('\n\tEXAMPLE: zip() - iterate over equal iterables\n')

l = [100, 20, 30, 8373]
t = (0, 10, 100, 100)

print(l)
print(t)

for x, y in zip(l, t):
    print(x, y)


# EXAMPLE: zip() - iterate over unequal iterables
print('\n\tEXAMPLE: zip() - iterate over unequal iterables\n')

l = [100, 20, 30, 8373, 909.99, 14]
t = (0, 10, 100, 100)

print(l)
print(t)

for x, y in zip(l, t):
    print(x, y)


# EXAMPLE: zip() - iterate over unequal iterables
print('\n\tEXAMPLE: zip() - iterate over unequal iterables\n')

l = [100, 20, 30, 8373]
t = (0, 10, 100, 100)
s = 'zxcvb'


print(l)
print(t)
print(s)

for x, y, k in zip(l, t, s):
    print(x, y, k)