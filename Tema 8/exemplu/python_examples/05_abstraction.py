
#
# abstraction
#


# EXAMPLE: abstraction implementation
print('\n\tEXAMPLE: abstraction implementation\n')

from abc import ABC, abstractmethod

class DCComics(ABC):
    company = 'DC'

    def __init__(self, name, hero_or_villain, has_superpower):
        self._name = name
        self._hero_or_villain = hero_or_villain
        self._has_superpower = has_superpower
        print(f'New {DCComics.company} character is created: {name} - {hero_or_villain}!\n')

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if name:
            self._name = name
        else:
            raise ValueError('Name cannot be an empty string')

    @property
    def has_superpower(self):
        return self._has_superpower

    @has_superpower.setter
    def has_superpower(self, has_superpower):
        self._has_superpower = has_superpower

    def use_superpower(self, superpower=''):
        if self.has_superpower:
            print(f'{self.name} is using their superpower: {superpower or "unknown power"}!')
        else:
            print(f'{self.name} does not have any superpowers!')

    def punch(self, character_name, where='face'):
        print(f'{self.name} punched {character_name} in the {where}!')

    # Abstract method to enforce implementation in all subclasses
    @abstractmethod
    def fight(self, opponent_name):
        pass


class Batman(DCComics):
    def __init__(self):
        super().__init__(name='Batman', hero_or_villain='hero', has_superpower=False)

    def fight(self, opponent):
        print(f'{self.name} is fighting {opponent}!')
        self.use_superpower()
        self.punch(opponent, 'head')

    @staticmethod
    def batman_history():
        print("Batman was created by the artist Bob Kane and writer Bill Finger, "
              "and debuted in the 27th issue of the comic book Detective Comics on March 30, 1939.")

class Superman(DCComics):
    def __init__(self, weakness):
        super().__init__(name='Superman', hero_or_villain='hero', has_superpower=True)
        self._weakness = weakness

    @property
    def weakness(self):
        return self._weakness

    @weakness.setter
    def weakness(self, weakness):
        self._weakness = weakness

    def fight(self, opponent):
        print(f'{self.name} is fighting {opponent}!')
        self.use_superpower('heat vision')


batman = Batman()
superman = Superman('kryptonite')

batman.fight(superman.name)
superman.fight(batman.name)

# Following examples are expected to fail


# EXAMPLE: abstract class can't be instantiated

print('\n\tEXAMPLE: abstract class can\'t be instantiated\n')

from abc import ABC, abstractmethod

class DCComics(ABC):
    company = 'DC'

    def __init__(self, name, hero_or_villain, has_superpower):
        self._name = name
        self._hero_or_villain = hero_or_villain
        self._has_superpower = has_superpower
        print(f'New {DCComics.company} character is created: {name} - {hero_or_villain}!\n')

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if name:
            self._name = name
        else:
            raise ValueError('Name cannot be an empty string')

    @property
    def has_superpower(self):
        return self._has_superpower

    @has_superpower.setter
    def has_superpower(self, has_superpower):
        self._has_superpower = has_superpower

    def use_superpower(self, superpower=''):
        if self.has_superpower:
            print(f'{self.name} is using their superpower: {superpower or "unknown power"}!')
        else:
            print(f'{self.name} does not have any superpowers!')

    def punch(self, character_name, where='face'):
        print(f'{self.name} punched {character_name} in the {where}!')

    # Abstract method to enforce implementation in all subclasses
    @abstractmethod
    def fight(self, opponent_name):
        pass


class Batman(DCComics):
    def __init__(self):
        super().__init__(name='Batman', hero_or_villain='hero', has_superpower=False)

    def fight(self, opponent):
        print(f'{self.name} is fighting {opponent}!')
        self.use_superpower()
        self.punch(opponent, 'head')

    @staticmethod
    def batman_history():
        print("Batman was created by the artist Bob Kane and writer Bill Finger, "
              "and debuted in the 27th issue of the comic book Detective Comics on March 30, 1939.")

dc_char = DCComics('Joker', 'villan', False)


# EXAMPLE: child class must implement all abstract methods
print('\n\tEXAMPLE: child class must implement all abstract methods\n')

from abc import ABC, abstractmethod

class DCComics(ABC):
    company = 'DC'

    def __init__(self, name, hero_or_villain, has_superpower):
        self._name = name
        self._hero_or_villain = hero_or_villain
        self._has_superpower = has_superpower
        print(f'New {DCComics.company} character is created: {name} - {hero_or_villain}!\n')

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if name:
            self._name = name
        else:
            raise ValueError('Name cannot be an empty string')

    @property
    def has_superpower(self):
        return self._has_superpower

    @has_superpower.setter
    def has_superpower(self, has_superpower):
        self._has_superpower = has_superpower

    def use_superpower(self, superpower=''):
        if self.has_superpower:
            print(f'{self.name} is using their superpower: {superpower or "unknown power"}!')
        else:
            print(f'{self.name} does not have any superpowers!')

    def punch(self, character_name, where='face'):
        print(f'{self.name} punched {character_name} in the {where}!')

    # Abstract method to enforce implementation in all subclasses
    @abstractmethod
    def fight(self, opponent_name):
        pass


class Batman(DCComics):
    def __init__(self):
        super().__init__(name='Batman', hero_or_villain='hero', has_superpower=False)

    @staticmethod
    def batman_history():
        print("Batman was created by the artist Bob Kane and writer Bill Finger, "
              "and debuted in the 27th issue of the comic book Detective Comics on March 30, 1939.")

batman = Batman()