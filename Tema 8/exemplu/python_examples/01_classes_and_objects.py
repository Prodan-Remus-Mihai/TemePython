
#
#  classes
#


# EXAMPLES: define a class and create an object
print('\n\tEXAMPLES: define a class and create an object\n')

class DCComics:
    """This is a class that defines a comic book company"""
    pass


print(f'Class name -> {DCComics.__name__ }')
print(f'Class docstring -> {DCComics.__doc__ }')

dc = DCComics()
print(f'Class instance -> {dc}')

print(f'Class instance type -> { type(dc) }')
print(f'Is given object an instance of a class -> { isinstance(dc, DCComics) }'  )


# EXAMPLES: defne class attributes
print('\n\tEXAMPLES: defne class attributes\n')

class DCComics:

    name = 'Batman'
    hero_or_villan = 'hero'

    print(f'New character is created {name} - {hero_or_villan}!')


character = DCComics() # object - class instance

print( character.name )
print( character.hero_or_villan )


# EXAMPLES: define __init__()
print('\n\tEXAMPLES: define __init__()\n')

class DCComics:

    def __init__(self):  # constructor
        name = 'Batman' # class attribute
        hero_or_villan = 'hero'   # class attribute
        print(f'New character is created {name} - {hero_or_villan}!')


character = DCComics() # object - class instance



# EXAMPLES: define instance attributes in __init__
print('\n\tEXAMPLES: define instance attributes in __init__\n')

class DCComics:

    def __init__(self, name, hero_or_villan):
        self.name = name
        self.hero_or_villan = hero_or_villan
        print(f'New character is created {name} - {hero_or_villan}!')

batman = DCComics(name='Batman', hero_or_villan='hero') # first class instance
superman = DCComics(name='Superman', hero_or_villan='hero') # second class instance


# EXAMPLES: class attributes v s instance attributes
print('\n\tEXAMPLES: class attributes v s instance attributes\n')

class DCComics:

    company = 'DC'

    def __init__(self, name, hero_or_villan):
        self.name = name
        self.hero_or_villan = hero_or_villan
        print(f'New character is created {name} - {hero_or_villan}!\n')


batman = DCComics('Batman','hero')
joker = DCComics('Joker', 'villan')

print(f'Instance attribute name is: {batman.name}')
print(f'Instance attribute name is: {joker.name}')

print(f'Class attribute company is: {batman.company}')
print(f'Class attribute company is: {joker.company}')

print('\nChanging class attribute value!\n')

DCComics.company = 'marvel'

print(f'Class attribute company is: {batman.company}')
print(f'Class attribute company is: {joker.company}')


# EXAMPLES: define instance methods
print('\n\tEXAMPLES: define instance methods\n')

class DCComics:

    company = 'DC'

    def __init__(self, name, hero_or_villan, has_superpower):
        self.name = name
        self.hero_or_villan = hero_or_villan
        self.has_superpower = has_superpower
        print(f'New character is created {name} - {hero_or_villan}!\n')



    def use_superpower(self, superpower = ''):
        if self.has_superpower:
            print(f'{self.name} is using his superpower: {superpower or "unknown power"}!')
        else:
            print(f'{self.name} does not have any superpowers!')

    def punch(self, character_name, where = 'face'):
        print(f'{self.name} punched {character_name} in the {where}!')



batman = DCComics('Batman','hero', False)
joker = DCComics('Joker', 'villan', False)

batman.use_superpower()
batman.punch(joker.name)

joker.use_superpower()
joker.punch(batman.name)





# EXAMPLES: define class method
print('\n\tEXAMPLES: define class method\n')

class DCComics:

    company = 'DC'

    def __init__(self, name, hero_or_villan, has_superpower):
        self.name = name
        self.hero_or_villan = hero_or_villan
        self.has_superpower = has_superpower
        print(f'New character is created {name} - {hero_or_villan}!\n')


    def use_superpower(self, superpower = ''):
        if self.has_superpower:
            print(f'{self.name} is using his superpower: {superpower or "unknown power"}!')
        else:
            print(f'{self.name} does not have any superpowers!')

    def punch(self, character_name, where):
        print(f'{self.name} punched {character_name} in the {where}!')

    @staticmethod
    def batman_history():
        print("Batman was created by the artist Bob Kane and writer Bill Finger, "
              "and debuted in the 27th issue of the comic book Detective Comics on March 30, 1939.")



batman = DCComics('Batman','hero', False)

DCComics.batman_history()   # recommended
batman.batman_history()     # not recommended

batman.use_superpower()




# EXAMPLE: self param
print('\n\tEXAMPLE: self param\n')

class SomeClassName:

    def some_method_name(self):
        print('this is method.')

object1 = SomeClassName()
object1.some_method_name()  # standard convention

SomeClassName.some_method_name(object1) # what it does under the hood

# Following examples are expected to fail

# EXAMPLES: define attributes in __init__ - missing arguments
print('\n\tEXAMPLES: define attributes in __init__ - missing arguments\n')

class DCComics:

    def __init__(self, name, hero_or_villan):
        self.name = name
        self.hero_or_villan = hero_or_villan
        print(f'New character is created {name} - {hero_or_villan}!')

character = DCComics() # object - class instance
