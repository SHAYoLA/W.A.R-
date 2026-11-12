class Game:
    def __init__(self, name, story):
        self.name = name
        self.story = story

       #Randomize the race the player gets
class Combatant:
    def __init__(self, player):
        self.player = player

    def player_name(self):
        print("")

class Battle_class:
    def __init__(self, knight, mage, ranger):
        self.knight = knight
        self.mage = mage
        self.ranger = ranger

class HeroCombatant(Combatant):
    #Hero characteristics 
    def __init__(self, name,):
        super().__init__()