
#
# inheritance
#


# EXAMPLES: class inheritance
print('\n\tEXAMPLES: class inheritance\n')

class DCComics:

    company = 'DC'

    def __init__(self, name, hero_or_villan, has_superpower):
        self._name = name
        self._hero_or_villan = hero_or_villan
        self._has_superpower = has_superpower
        print(f'New {DCComics.company} character is created: {name} - {hero_or_villan}!\n')

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if name != '':
            self._name = name
        else:
            raise ValueError('Name cannot be an empty string')


    @property
    def has_superpower(self):
        return self._has_superpower

    @has_superpower.setter
    def has_superpower(self, has_superpower):
        self._has_superpower = has_superpower

    def use_superpower(self, superpower = ''):
        if self.has_superpower:
            print(f'{self.name} is using his superpower: {superpower or "unknown power"}!')
        else:
            print(f'{self.name} does not have any superpowers!')

    def punch(self, character_name, where = 'face'):
        print(f'{self.name} punched {character_name} in the {where}!')


class Batman(DCComics):

    def __init__(self):
        super().__init__(name='Batman', hero_or_villan = 'hero', has_superpower= False)

    def batman_fight(self, opponent):

        print(f'{self.name} is fighting {opponent}!')

        self.use_superpower()
        self.punch(opponent, 'head')


    @staticmethod
    def batman_history():
        print("Batman was created by the artist Bob Kane and writer Bill Finger, "
              "and debuted in the 27th issue of the comic book Detective Comics on March 30, 1939.")

class Superman(DCComics):

    def __init__(self, weakness):
        super().__init__(name='Superman', hero_or_villan = 'hero', has_superpower= True)
        self.weakness = weakness


    @property
    def weakness(self):
        return self._weakness

    @weakness.setter
    def weakness(self, weakness):
        self._weakness = weakness


batman = Batman()
superman = Superman('kryptonite')

batman.batman_fight(superman.name)
superman.use_superpower('x-ray vision')