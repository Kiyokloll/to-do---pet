from random import randint

class Pet(object):
    hunger_max = 10
    hunger_warning = 4
    hunger_reduce = 2

    energy_max = 10
    energy_warning = 4
    energy_reduce = 2

    excitement_max = 10
    excitement_warning = 4
    excitement_reduce = 2

    def __init__(self, name):
        self.name = name
        self.hunger = randint(1, self.hunger_max)
        self.energy = randint(1, self.energy_max)
        self.excitement = randint(1, self.excitement_max)

    @property
    def mood(self):
        if self.hunger <= self.hunger_warning:
            return "hungry"
        elif self.energy <= self.energy_warning:
            return "tired"
        elif self.excitement <= self.excitement_warning:
            return "bored"
        else:
            return "happy"

    def __str__(self):
        return f"{self.name} is {self.mood}."
