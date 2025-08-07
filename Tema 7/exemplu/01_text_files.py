
#
# text files
#


# EXAMPLES: open a file -  get file properties
print('\n\tEXAMPLES: open a file -  get file properties\n')

file_name = 'test_file.txt'

with open(file_name) as f:
    print( type(f) )
    print(f'file name is: {f.name}')
    print(f'Is file readable: {f.readable()}')
    print(f'Operation mode is: {f.mode}')
    print(f'Is file writable: {f.writable()}')
    print(f'Is file closed: {f.closed}')



# EXAMPLES: context manager automatically closes the file.
print('\n\tEXAMPLES: context manager automatically closes the file.\n')

with open('test_file.txt') as f:
    print('Inside the context manager.')
    print(f'Is file closed: {f.closed}')

print('Outside of the context manager.')
print(f'Is file closed: {f.closed}')


# EXAMPLES: reading mode - read()
print('\n\tEXAMPLES: reading mode - read()\n')

with open('test_file.txt', 'r') as f:
    text = f.read()
    print(text)


# EXAMPLES: reading mode - readlines()
print('\n\tEXAMPLES: reading mode - readlines()\n')

with open('test_file.txt', 'r') as f:
    text = f.readlines()
    print(text)


# EXAMPLES: reading mode - readline()
print('\n\tEXAMPLES: reading mode - readline()\n')

with open('test_file.txt', 'r') as f:
    line = f.readline()
    print(line)
    line = f.readline()
    print(line)



# EXAMPLES: file object is an iterable
print('\n\tEXAMPLES: file object is an iterable\n')

with open('test_file.txt', 'r') as f:
    for line in f:
        print(line, end='')


# EXAMPLES: open a file in a writing mode -  get file properties
print('\n\tEXAMPLES: open a file in a writing mode -  get file properties\n')

with open('test_file_2.txt', 'w') as f:
    print( type(f) )
    print(f'file name is: {f.name}')
    print(f'Is file readable: {f.readable()}')
    print(f'Operation mode is: {f.mode}')
    print(f'Is file writable: {f.writable()}')
    print(f'Is file closed: {f.closed}')


# EXAMPLES: write to an unexisting file
print('\n\tEXAMPLES: write to an unexisting file\n')

with open('test_file_3.txt', 'w') as f:
    f.write('abcd')
    print(f'file name is: {f.name}')


# EXAMPLES: write to an existing file
print('\n\tEXAMPLES: write to an existing file\n')

print('Original file content:\n')

with open('test_file_3.txt', 'r') as f:
    print( f.read())

with open('test_file_3.txt', 'w') as f:
    f.write('This is a new contents.\nFile is overwritten.')


print('\nFile content after writing:\n')
with open('test_file_3.txt', 'r') as f:
    print( f.read())



# EXAMPLES: write to a file - writelines()
print('\n\tEXAMPLES: write to a file - writelines()\n')

with open('test_file_3.txt', 'w') as f:
    f.writelines(['0000', '1111', '2222', '3333'])


with open('test_file_3.txt', 'r') as f:
    print( f.read())



# EXAMPLES: open a file in an appending mode -  get file properties
print('\n\tEXAMPLES: open a file in an appending mode -  get file properties\n')

with open('test_file_3.txt', 'a') as f:
    print( type(f) )
    print(f'file name is: {f.name}')
    print(f'Is file readable: {f.readable()}')
    print(f'Operation mode is: {f.mode}')
    print(f'Is file writable: {f.writable()}')
    print(f'Is file closed: {f.closed}')


# EXAMPLES: write to a file in appending mode
print('\n\tEXAMPLES: write to a file in appending mode\n')

print('Original file content:\n')

with open('test_file_3.txt', 'r') as f:
    print( f.read())

with open('test_file_3.txt', 'a') as f:
    f.write('This text is appended.')


print('\nFile content after appending:\n')
with open('test_file_3.txt', 'r') as f:
    print( f.read())


# EXAMPLES: open files in mixed mode
print('\n\tEXAMPLES: open files in mixed mode\n')

with open('test_file_3.txt', 'r+') as f:
    print('Original file content:\n')
    print( f.read() )

    f.write('987654321')

    f.seek(0) # move pointer to the start

    print('\nAfter writing:\n')
    print( f.read() )



# FOLLOWING EXAMPLE ARE EXPECTED TO FAIL


# EXAMPLES: open unexisting file in read mode
print('\n\tEXAMPLES: open unexisting file in read mode\n')

file_name = 'ABCD.txt'

with open(file_name) as f:
    print( type(f) )