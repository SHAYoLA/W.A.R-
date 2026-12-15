import random
# Game itself
# Keeps the available stories and handles story selection and battles.
class Game:
    #The combatants container
    all_combatants = []
    def __init__(self, name):
        self.name = name
        self.stories = {}
    #Do you want to play as the hero who is never remembered the antihero, or the main story line
    def story_choices(self, title, story):
        #Puts choice in so in this one it would put the player in the stories that are already created
        self.stories[title] = story.format(player=player)
        


#The users choices are listed out as 1,2, or 3 and makes sure it starts as 1
    def user_story(self):
        titles = list(self.stories)
        for number, title in enumerate(titles, start=1):
            print(f"{number}. {title}")

        while True:
            choice = input("Choose a story: ").strip()
            if choice.isdigit() and 1 <= int(choice) <= len(titles):
                title = titles[int(choice) - 1]
                return title, self.stories[title]
            print(f"Enter a number from 1 to {len(titles)}.")


    # Runs the turn-based battle until one combatant loses.
    def run_simulated_battle(self,player,villain,title_of_story):
        print(f"Battle start: {title_of_story}")
        print(f"{player.player} vs {villain.monster_name}")
        death_story = title_of_story == "Death of a Hero"

        while True:
            # Ask for the player's move and choose the villain's move.
            available_moves = ", ".join(player.battle_class.moveset.moveset)
            player_move = input(f"{player.player}, choose your move ({available_moves}) ").upper()
            villain_move = random.choice(villain.battle_class.moveset.moveset)

            print(f"{villain.monster_name} chooses to {villain_move}")

            # Apply the result of both combatants' moves.
            if player_move == "ATTACK" and villain_move.upper() != "SHIELD":
                print(f"{player.player} attacks {villain.monster_name}:")
                villain.attacks_received += 1
            elif player_move == "DODGE":
                if random.choice((True, False)):
                    print(f"{player.player}'s dodge is successful!")
                elif villain_move.upper() == "ATTACK":
                    print(f"{player.player}'s dodge fails and {villain.monster_name} hits!")
                    player.attacks_received += 1
                else:
                    print(f"{player.player}'s dodge fails, but {villain.monster_name} does not attack.")
            elif villain_move.upper() == "ATTACK" and player_move != "SHIELD":
                print(f"{villain.monster_name} attacks {player.player}:")
                player.attacks_received += 1
            elif villain_move.upper() == "DODGE":
                print(f"{villain.monster_name} dodges the attack!")

            print(f"{player.player} lives remaining: {max(0, 3 - player.attacks_received)}/3")
            print(f"{villain.monster_name} lives remaining: {max(0, 5 - villain.attacks_received)}/5")

            # Check whether either combatant has run out of lives.
            player_lost = player.attacks_received >= 3
            villain_lost = villain.attacks_received >= 5
            
            if death_story and villain_lost:
                player_lost = True
                villain_lost = False
            if player_lost:
                print(f"{player.player} has been defeated!")
            if villain_lost:
                print(f"{villain.monster_name} has been defeated!")
            if player_lost or villain_lost:
                break

        
# Defines the basic moves every battle class can use.
class Moveset:
    def __init__(self):
        self.moveset = ["Dodge", "Shield","Attack"]
# Gives each battle class a basic moveset.
class BattleClass:
    def __init__(self):
        self.moveset = Moveset()

# Stores the player's name, battle class, and damage received.
class Combatant:
    def __init__(self, battle_class):
        self.player = input("What is the name of your player? ")
        self.battle_class = battle_class
        self.attacks_received = 0

# Each battle class adds its own special move.
class KnightBattleClass(BattleClass):
    player_is = "Knight"
    special_move = "Slash"

    def __init__(self):
        super().__init__()
        self.moveset.moveset.append(self.special_move)


class MageBattleClass(BattleClass):
    player_is = "Mage"
    special_move = "Fireball"

    def __init__(self):
        super().__init__()
        self.moveset.moveset.append(self.special_move)


class RangerBattleClass(BattleClass):
    player_is = "Ranger"
    special_move = "Ballistic arrow"

    def __init__(self):
        super().__init__()
        self.moveset.moveset.append(self.special_move)

# Chooses one battle class at random for the player.
def battle_class_randomizer():
    battle_classes = [KnightBattleClass, MageBattleClass, RangerBattleClass]
    return random.choice(battle_classes)()

# Creates a villain with a random name and a basic moveset.
class VillainCombatant(Combatant):
    def __init__(self):
        self.battle_class = BattleClass()
        self.monster_name = random.choice(["The Blood Demon", "The Delusional Warlock", "The Opposing Kingdoms fighter","The Corrupt Governments knight"])
        self.attacks_received = 0


#These are the stories overall. The characters battle is more of a text based sim, this is the general plot line depending on what they get. The Game is rigged.
#If player gets "Death of a Hero" they will not beat the villain no matter what
# Set up the game, player, villain, and battle class.
game = Game("W.A.R")
villain = VillainCombatant()
player_battle_class = battle_class_randomizer()
player = Combatant(player_battle_class)
print(f"You have been assigned the {player.battle_class.player_is} class!")

# Add the three possible story paths to the game.
game.story_choices("Death of a Hero", f"There was once a mighty hero and their name was {player.player}. This persons face was never known to the world, and it never would be. It all started in the Capitol city, Lurk. There this {villain.monster_name}, had caused so much despair that the people were at the point they'd had enough. Of course rather than taking up arms themselves they chose you, and well you truly were a strong contender, but as hard as you try, you will never be enough. Forever irellevant, nobody can even remember your face, but it was enough to soe the seeds of a revolution, an age of rebbellion. Hero, you have died.\n\n")
game.story_choices("Falsify", f"I swear, there is just something off about it. Never before have I seen something so obviously a lie be accepted so easily. This is not a friend or foe situation when they have never been friend. Newarun has been infiltrated and it is so truly plain to see that this is the work of {villain.monster_name} and I {player.battle_class.player_is}, {player.player} swear upon my life it is true. The moment I raise my weapon, I am an enemy of my 'Ally' and my nation. Yet I must, so I do. I know I was right, and now they do too, only as it burns to the ground. \n\n")
game.story_choices("W.A.R", f"A glorious persuit I {player.battle_class.player_is}, {player.player} will venture through. Thats what I thought, but it only gets harder to bare, so I have decided I will be the sole decider of this war, everyone else will go home. I stare this {villain.monster_name} down, and I know, It is What we Aren't Ready for. I step forward and battle my way through, eventually smiting my opposition. I am the victor of this battle and this war.\n\n")

# Let the player choose a story, then display it and start the battle.
story_title, story = game.user_story()
print(story)
game.run_simulated_battle(player, villain, story_title)