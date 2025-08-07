
#
# encapsulation
#


# EXAMPLE: get and set functions
print('\n\tEXAMPLE: get and set functions\n')

class DCComics:

    company = 'DC'

    def __init__(self, name, hero_or_villan):
        self._name = name
        self._hero_or_villan = hero_or_villan
        print(f'New character is created {name} - {hero_or_villan}!\n')

    def get_name(self):
        return self._name

    def set_name(self, name):
        if name != '':
            self._name = name
        else:
            raise ValueError('Name cannot be an empty string')


batman = DCComics('Batman','hero')

print(f'Character name is -> {batman.get_name()}')

print(f'\nChanging the character name.\n')

batman.set_name('Bruce Wayne')

print(f'Character name is -> {batman.get_name()}')


# EXAMPLE: get and set decorators
print('\n\tEXAMPLE: get and set decorators\n')

class DCComics:

    company = 'DC'

    def __init__(self, name, hero_or_villan):
        self._name = name
        self._hero_or_villan = hero_or_villan
        print(f'New character is created {name} - {hero_or_villan}!\n')

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if name != '':
            self._name = name
        else:
            raise ValueError('Name cannot be an empty string')


batman = DCComics('Batman','hero')


print(f'Character name is -> { batman.name }') # accessing an attribute

print(f'\nChanging the character name.\n')

batman.name = 'Bruce Wayne' # setting an attribute

print(f'Character name is -> { batman.name }')


# Following example is expected to fail


# EXAMPLE: different access levels
print('\n\tEXAMPLE: different access levels\n')

class DCComics:


    def __init__(self, name, hero_or_villan):
        self.name = name # global
        self._hero_or_villan = hero_or_villan # protected
        self.__company = 'DC' # private
        print(f'New character is created {name} - {hero_or_villan}!')


batman = DCComics('Batman','hero')

print(batman.name)
print(batman._hero_or_villan)
print(batman.__company) # private attribute can't be accessed