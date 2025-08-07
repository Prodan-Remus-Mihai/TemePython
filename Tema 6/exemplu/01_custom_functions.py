
#
# functions
#

# EXAMPLE: function type
print('\n\tEXAMPLE: function type\n')

def say_hello():
    print("Hello!")

print( type(say_hello) )


# EXAMPLE: define a function - no explicit return
print('\n\tEXAMPLE: define a function - no explicit return\n')

def say_hello():
    print("Hello!")

# assign a function to a variable
function_result = say_hello()

# pass function as parameter
print( type(function_result) )


# EXAMPLE: custom function with params
print('\n\tEXAMPLE: custom function with params\n')

def sum_all_numbers(a, b, c):
        result = a + b + c
        return result

print( sum_all_numbers(10, 20, 30) )


# EXAMPLE: custom function with params - add param and return type hint
print('\n\tEXAMPLE: custom function with params - add param and return type hin\n')

def sum_all_numbers(a: int, b: int, c: int) -> int:
    result = a + b + c
    return result


x = sum_all_numbers(10, 20, 30)
print(x)

# EXAMPLE: custom function - expression in return
print('\n\tEXAMPLE: custom function - expression in return\n')

def sum_all_numbers(a, b, c):
        return a + b + c

print( sum_all_numbers(a = 10, b = 20, c = 30) )
print( sum_all_numbers(10, 20, 30) )


# EXAMPLE: custom function with multiple returns
print('\n\tEXAMPLE: custom function with multiple returns\n')

def are_all_positive(numbers:list) -> bool:
    print(f'Check if all numbers are positive: {numbers}')
    for number in numbers:
        if number < 0:
            return False
    return True

data = [1, 2, -3, 4, 5]

are_all_positive(numbers=data)