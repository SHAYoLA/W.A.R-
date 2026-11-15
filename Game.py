import random
class Game:
    all_combatants = []
    def __init__(self, name):
        self.name = name
        self.stories = {}

    def story_choices(self, title, story):
        self.stories[title] = story



    def user_story(self):
        title = random.choice(list(self.stories))
        return random.choice(list(self.stories.values()))


    def run_simulated_battle(self,player,villain,title_of_story):
        



class Moveset:
    def __init__(self):
        self.moveset = ["Dodge", "Shield","Attack"]

class BattleClass:
    def __init__(self):
        self.moveset = Moveset()


class Combatant:
    def __init__(self, battle_class):
        self.player = input("What is the name of your player")
        self.battle_class = battle_class


class KnightBattleClass(BattleClass):
    player_is = "Knight"


class MageBattleClass(BattleClass):
    player_is = "Mage"


class RangerBattleClass(BattleClass):
    player_is = "Ranger"


def battle_class_randomizer():
    battle_classes = [KnightBattleClass, MageBattleClass, RangerBattleClass]
    return random.choice(battle_classes)()


class VillainCombatant(Combatant):
    def __init__(self):
        self.monster_or_some_evil = ["Blood Demon", "Delusional Warlock", "Opposing Kingdom","Corrupt Government"]
        return random.choice(self.monster_or_some_evil)





#These are the stories overall. The characters battle is more of a text based sim, this is the general plot line depending on what they get. The Game is rigged.
#If player gets "Death of a Hero" they will not beat the villain no matter what
Game.story_choices("Death of a Hero", f"There was once a mighty hero and their name was {Combatant.player}. This persons face was never known to the world, and it never would be. It all started in the Capitol city, Lurk. There this {VillainCombatant.monster_or_some_evil}, had caused so much despair that the people were at the point they'd had enough. Of course rather than taking up arms themselves they chose you, and well you truly were a strong contender, but as hard as you try, yo will never be enough. Forever irellevant, nobody can even remember your face, but it was enough to soe the seeds of a revolution, an age of rebbellion. Hero, you have died.")
Game.story_choices("Falsify", f"I swear, there is just something off about it. Never before have I seen something so obviously a lie be accepted so easily. This is not a friend or foe situation when they have never been friend. Newarun has been infiltrated and it is so truly plain to see that this is the work of {VillainCombatant.monster_or_some_evil} and I {battle_class_randomizer.battle_class}, {Combatant.player} swear upon my life it is true. The moment I raise my weapon, I am an enemy of my 'Ally' and my nation. Yet I must, so I do. I know I was right, and now they do too, only as it burns to the ground. ")
Game.story_choices("W.A.R", f"A glorious persuit I {battle_class_randomizer.battle_class}, {Combatant.player} will venture through. Thats what I thought, but it only gets harder to bare, so I have decided I will be the sole decider of this war, everyone else will go home. I stare this {VillainCombatant.monster_or_some_evil} down, and I know, It is What we Aren't Ready for. I step forward and battle my way through, eventually smiting my opposition. I am the victor of this battle and this war.")
Game.run_simulated_battle()