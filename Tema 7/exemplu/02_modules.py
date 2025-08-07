
#
# modules
#


# EXAMPLE: import module
print('\n\tEXAMPLE: import module\n')

import math

result = math.sin(45)
print(result)


# EXAMPLE: import module as alias
print('\n\tEXAMPLE: import module as alias\n')

import math as m

result = m.sin(45)
print(result)


# EXAMPLE: import specific function from a module
print('\n\tEXAMPLE: import specific function from a module\n')

from math import sin, cos

result_sin = sin(45)
result_cos = cos(45)
print(result_sin, result_cos)


# EXAMPLE: import everything from a module
print('\n\tEXAMPLE: import everything from a module\n')

from math import *

result_sin = sin(45)
result_cos = cos(45)
result_acos = acos(0)
print(result_sin, result_cos, result_acos)


# EXAMPLE: import custom module
print('\n\tEXAMPLE: import custom module\n')

import test_module as tm

tm.test_function_1()
tm.test_function_2()


# EXAMPLE: imported module is an object
print('\n\tEXAMPLE: imported module is an object\n')

import test_module as tm
import math

print( type(tm) )
print( type(math) )


# EXAMPLE: imported module from a package
print('\n\tEXAMPLE: imported module from a package\n')

from test_package import test_module_1, test_module_2


test_module_1.test_function_3()
test_module_2.test_function_6()


# EXAMPLE: imported module from a package with alias
print('\n\tEXAMPLE: imported module from a package with alias\n')

from test_package import test_module_1 as tm_1, test_module_2 as tm_2


tm_1.test_function_3()
tm_2.test_function_6()


# EXAMPLE: import module from a package and function from a module
print('\n\tEXAMPLE: import module from a package and function from a module\n')

from test_package.test_module_2 import test_function_6

test_function_6()