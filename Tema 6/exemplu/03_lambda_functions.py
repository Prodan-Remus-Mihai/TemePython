
#
# lambda function
#


# EXAMPLE: define a lambda function
print('\n\tEXAMPLE: define a lambda function\n')

x = lambda  a, b: a * b

print(x(10, 10))


# EXAMPLE: lambda is an anonymous function
print('\n\tEXAMPLE: lambda is an anonymous function\n')

x = lambda  a, b: a * b

print(x, type(x))

def a_times_b(a, b):
    return a * b

print( a_times_b, type(a_times_b))


# EXAMPLE: lambda accepts a single exception
print('\n\tEXAMPLE: lambda accepts a single exception\n')

x = lambda  numbers: [number for number in numbers if number % 2 == 0]

print( x(range(20) ))