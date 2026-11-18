import random
class Game:
    all_combatants = []
    def __init__(self, name):
        self.name = name
        self.stories = {}

    def story_choices(self, title, story, player_name):
        self.stories[title] = story.format(player_name=player_name)



    def user_story(self):
        title = random.choice(list(self.stories))
        return random.choice(list(self.stories.values()))


    def run_simulated_battle(self,player,villain,title_of_story):
        print(f"Battle start: {title_of_story}")
        print(f"{player.player} vs {villain.monster_name}")

        while True: 
            player_move = input(f"{player.player}, choose your move (Dodge, Shield, Attack)")
            villain_move = random.choice(player.battle_class.moveset.moveset)

            print(f"{villain.monster_name} chooses to {villain_move}")

            if player_move == "Attack" and villain_move != "Shield": 
                print(f"{player.player} attacks {villain.monster_name}:")
                break
            elif villain_move == "Attack" and player_move != "Shield":
                print(f"{villain.monster_name} attacks {player.player}:")
                break
            elif player_move == "Dodge":
                print(f"{player.player} dodges the attack!")
            elif villain_move == "Dodge":
                print(f"{villain.monster_name} dodges the attack!")
        print("the battle continues...\n")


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
        super().__init__(BattleClass())
        self.monster_name = random.choice(["Blood Demon", "Delusional Warlock", "Opposing Kingdom","Corrupt Government"])


#These are the stories overall. The characters battle is more of a text based sim, this is the general plot line depending on what they get. The Game is rigged.
#If player gets "Death of a Hero" they will not beat the villain no matter what
        game = Game("W.A.R")
        villain = VillainCombatant()
        game.story_choices("Death of a Hero", f"There was once a mighty hero and their name was {player_name}. This persons face was never known to the world, and it never would be. It all started in the Capitol city, Lurk. There this {Villain.monster_name}, had caused so much despair that the people were at the point they'd had enough. Of course rather than taking up arms themselves they chose you, and well you truly were a strong contender, but as hard as you try, yo will never be enough. Forever irellevant, nobody can even remember your face, but it was enough to soe the seeds of a revolution, an age of rebbellion. Hero, you have died.")
        game.story_choices("Falsify", f"I swear, there is just something off about it. Never before have I seen something so obviously a lie be accepted so easily. This is not a friend or foe situation when they have never been friend. Newarun has been infiltrated and it is so truly plain to see that this is the work of {Villain.monster_name} and I {battle_class_randomizer.battle_class}, {player_name} swear upon my life it is true. The moment I raise my weapon, I am an enemy of my 'Ally' and my nation. Yet I must, so I do. I know I was right, and now they do too, only as it burns to the ground. ")
        game.story_choices("W.A.R", f"A glorious persuit I {battle_class_randomizer.battle_class}, {player_name} will venture through. Thats what I thought, but it only gets harder to bare, so I have decided I will be the sole decider of this war, everyone else will go home. I stare this {Villain.monster_name} down, and I know, It is What we Aren't Ready for. I step forward and battle my way through, eventually smiting my opposition. I am the victor of this battle and this war.")
        player_battle_class = battle_class_randomizer()
        player = Combatant(player_battle_class)
        game.run_simulated_battle(player, villain, "W.A.R")