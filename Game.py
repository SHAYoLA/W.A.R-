class Game:
    all_combatants = []
    def __init__(self, name):
        self.name = name 
       #Randomize the race the player gets     
class Combatant:
    def __init__(self, player, boss):
        player_name = input("What is the name of your player")
        self.player = player_name
        
class Battle_class:
    def __init__(self, knight, mage, ranger):
        self.knight = knight
        self.mage = mage
        self.ranger = ranger

class HeroCombatant(Combatant):
    def __init__(self):
        super().__init__()

@classmethod:
    def combatant_moveset(cls):
        for Combatant in Combatant.all_combatants:
            