
#
# exceptions
#


# EXAMPLE: exceptions are objects
print('\n\tEXAMPLE: exceptions are objects\n')

ex_1 = ValueError('Oh no!')

print( type(ex_1) )

ex_2 = TypeError('Oh no!')

print( type(ex_2) )


# EXAMPLE: exceptions have hierarchy
print('\n\tEXAMPLE: exceptions have hierarchy\n')

print (f'issubclass(ValueError, Exception) -> {issubclass(ValueError, Exception)}')
print (f'issubclass(ValueError, BaseException) -> {issubclass(ValueError, BaseException)}')
print (f'issubclass(Exception, BaseException) -> {issubclass(Exception, BaseException)}')
print (f'issubclass(Exception, KeyError) -> {issubclass(Exception, KeyError)}')



# EXAMPLE: handling an exception
print('\n\tEXAMPLE: handling an exception\n')

a = 1
b = 0

try:
    result = a / b
    print(f'{a}/{b} = {result}')
except ZeroDivisionError as ex:
    print(f'An exception is raised: {type(ex)} \n {ex}')

print("Continue program...")




# EXAMPLE: no exception
print('\n\tEXAMPLE: no exception\n')

a = 1
b = 1
try:
    result = a / b
    print(f'{a}/{b} = {result}')
except ZeroDivisionError as ex:
    print(f'An exception is raised: {type(ex)} \n {ex}')

print("Continue program...")




# EXAMPLE: multiple exceptions
print('\n\tEXAMPLE: multiple exceptions\n')

a = 1
b = 'abc' # change value to 0 to catch different exception

try:
    result = a / b
    print(f'{a}/{b} = {result}')
except TypeError as ex:
    print(f'An exception is raised: {type(ex)} \n {ex}')
except ZeroDivisionError as ex:
    print(f'An exception is raised: {type(ex)} \n {ex}')

print("Continue program...")



# FOLLOWING EXAMPLES WILL FAIL


# EXAMPLE: finally clause
print('\n\tEXAMPLE: finally clause\n')

a = 2
b = 0

try:
    result = a / b
    print(f'{a}/{b} = {result}')
except ZeroDivisionError as ex:
    print(f'An exception is raised: {type(ex)} \n {ex}')
    raise
finally:
    print('Please don\'t do this!')

print("Continue program...")


# EXAMPLE: manually raise an exception
print('\n\tEXAMPLE: manually raise an exception\n')

name = 'ABC'

if name != "John":
    raise ValueError(f'You can\'t enter!')

print(f'Welcome {name}!')


# EXAMPLE: handle and re-raise an exceptions
print('\n\tEXAMPLE: multiple exceptions\n')

a = 2
b = 0
try:
    result = a / b
    print(f'{a}/{b} = {result}')
except ZeroDivisionError as ex:
    print(f'An exception is raised: {type(ex)} \n {ex}')
    raise

print("Continue program...")



# EXAMPLE: program termination
print('\n\tEXAMPLE: program termination\n')

a = 1
b = 0
result = a / b
print(result)