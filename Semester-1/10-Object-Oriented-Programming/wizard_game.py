# this code combines encapsulation and file I/O
# the file this code uses is called "game_data.py"
'''
import random

class Wizard:
    def __init__(self, name, seed_value):
        self.name = name
        self.health = 100
        # Create a private random number generator instance for this specific object
        self.rng = random.Random(seed_value)
        
    def cast_spell(self, target):
        # Use the internal generator (rng) not the global random
        damage = self.rng.randint(10, 30)
        
        target.health = target.health - damage
        
        print(f"{self.name} casts a fireball at {target.name} for {damage} damage!")

    def heal(self):
        self.health += 20
        print(f"{self.name} drinks a potion and heals 20 HP.")

    def get_status(self):
        return f"Wizard: {self.name} | Current HP: {self.health}"
'''

# import the Wizard class from our module file
from game_data import Wizard

if __name__ == '__main__':

    # write your solution here
    seed_value1 = int(input("Enter seed for Wizard 1: "))
    seed_value2 = int(input("Enter seed for Wizard 2: "))

    w1 = Wizard("Merlin", seed_value1)
    w2 = Wizard("Voldemort", seed_value2)
    
    w1.cast_spell(w2)
    w2.cast_spell(w1)
    w1.heal()
    print("------------------------------")
    print(w1.get_status())
    print(w2.get_status())
    print("------------------------------")
