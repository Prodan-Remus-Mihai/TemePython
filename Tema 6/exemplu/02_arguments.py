
#
# function arguments
#


# EXAMPLE: positional arguments
print('\n\tEXAMPLE: positional arguments\n')

def some_func(x, y):
    print(f' param x is {x}')
    print(f' param y is {y}')

some_func(1, 2)



# EXAMPLE: named arguments
print('\n\tEXAMPLE: named arguments\n')

def some_func(x, y):
    print(f' param x is {x}')
    print(f' param y is {y}')

some_func(y=1, x=2)


# EXAMPLE: positional and named arguments can be mixed
print('\n\tEXAMPLE: positional and named arguments can be mixed\n')

def some_func(x, y, a, b):
    print(f' Positional argument x is {x}')
    print(f' Positional argument y is {y}')
    print(f' Named argument a is {a}')
    print(f' Named argument b is {b}')

some_func(10, 40, b = 30, a = 100)



# EXAMPLE: default values
print('\n\tEXAMPLE: default values\n')

def some_func(x, y, z = 10):
    print(f' param x is {x}')
    print(f' param y is {y}')
    print(f' param z is {z}')

some_func(1, 2)


# EXAMPLE: overwrite default value
print('\n\tEXAMPLE: overwrite default value\n')

def some_func(x, y, z = 10):
    print(f' param x is {x}')
    print(f' param y is {y}')
    print(f' param z is {z}')

some_func(1, 2, z = 90)



# EXAMPLE: define * arg function
print('\n\tEXAMPLE: define * arg function\n')

def some_func(*args):
    print(type(args))
    print(args)

some_func(10, 20, ['abc', True], 0.9)


# EXAMPLE: define * arg function - no arguments passed
print('\n\tEXAMPLE: define * arg function - no arguments passed\n')

def some_func(*args):
    print(args, type(args))

some_func()


# EXAMPLE: args is just a convention
print('\n\tEXAMPLE: args is just a convention\n')

def some_func(*abc):
    print(abc, type(abc))

some_func(0.1, 0.2, 0.3)


# EXAMPLE: * args can be combined with positional arguments
print('\n\tEXAMPLE: * args can be combined with positional arguments\n')

def some_func(x, y, *args):
    print(x, type(x))
    print(y, type(y))
    print(args, type(args))

some_func(0.1, 0.2, 0.3, 0.4, 0.5)


# EXAMPLE: working with * arguments
print('\n\tEXAMPLE: working with * arguments\n')

def some_func(*args):

    for argument in args:
        print(argument, type(argument))

some_func(10, 20, ['abc', True], 0.9)


# EXAMPLE: keyword-only arguments
print('\n\tEXAMPLE: keyword-only arguments\n')

def some_func(a,b, c, *, d, e, f):
        print(a)
        print(b)
        print(c)
        print(d)
        print(e)
        print(f)

some_func(1, 2 , 3, d = 4, e = 5, f = 6)



# EXAMPLE: arbitrary keyword-only arguments
print('\n\tEXAMPLE: arbitrary keyword-only arguments\n')

def some_func(a,b, **kwargs):
        print(a)
        print(b)
        print(kwargs)

some_func(1, 2 , d = 4, e = 5, f = 6)


# EXAMPLE: kwarg is just a convention
print('\n\tEXAMPLE: kwarg is just a convention\n')

def some_func(a,b, **qwerty):
        print(a)
        print(b)
        print(qwerty)

some_func(1, 2 , d = 4, e = 5, f = 6)


# EXAMPLE: all parameters
print('\n\tEXAMPLE: all parameters\n')

def full_example(director, *movies, **info):
    print(f"{director}\n")

    for movie in movies:
        print(f"{movie}", end=' ')

    print("\n\nAdditional info:")
    for key, value in info.items():
        print(f"  {key}: {value}")

full_example(
    "Quentin Tarantino",
    'Reservoir Dogs', 'True Romance', 'Pulp Fiction', 'Jackie Brown', 'Kill Bill',
    age=62,
    country='USA',
    palme_d_or = 1,
    academy_awards=2
)

# FOLLOWING EXAMPLES WILL FAIL

# EXAMPLE: positional arguments must be defined before * args
print('\n\tEXAMPLE: positional arguments must be defined before * args\n')

def some_func(*args, x, y):
    print(x, type(x))
    print(y, type(y))
    print(args, type(args))

some_func(0.1, 0.2, 0.3, 0.4, 0.5)