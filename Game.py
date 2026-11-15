import random
class Game:
    all_combatants = []
    def __init__(self, name):
        self.name = name
        self.stories = {}
       #Randomize the race the player gets 

    def story_choices(self, title, story):
        self.stories[title] = story



    def user_story(self,title):
        


class Combatant:
    def __init__(self):
        self.player = input("What is the name of your player")
    
        

class KnightCombatant(Combatant):
    player_is = "Knight"

class MageCombatant(Combatant):
    player_is = "Mage"

class RangerCombatant(Combatant):
    player_is = "Ranger"

def battle_class_randomizer():
    battle_class = [KnightCombatant, MageCombatant, RangerCombatant]
    return random.choice(battle_class)


@classmethod
def combatant_moveset(cls):
    for Combatant in Combatant.all_combatants:
        print("")





Game.story_choices("Death of a Hero", f"There was once a mighty hero and their name was {Combatant.player}. This persons face was never known to the world, and it never would be. It all started in the Capitol city, Lurk. There this")