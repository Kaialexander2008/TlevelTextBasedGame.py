# Afterlight Survival - Text-Based Zombie Game
# Created by: Kai Alexander
# Date Started: 16/9/25
# T-Level Digital Software Production


import time
import sys
import random

# -------------------- Text and display functions --------------------

# speak with characters. all characters output a different color as stated in the part below

#all text is the same speed to keep dialogue organised and neat.

def narrate(text, speed=0.08):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
def vince_speak(text, color="\033[93m", delay=0.08):
    narrate(color + text + RESET, delay)

def speak(text, color="\033[94m", delay=0.08):
    narrate(color+ text +RESET, delay)

def maya_speak(text, color="\033[95m", delay=0.08):
    narrate(color+ text + RESET, delay)

def nurse_speak(text, color="\033[96m", delay=0.008):
    print(color + text + RESET, delay)

def priest_speak(text, color="\033[1m", delay=0.008):
    narrate(color+ text + RESET, delay)


# --------------- Color codes --------------------
RED = "\033[91m"
BLUE = "\033[94m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
WHITE = "\033[97m"
MAGENTA = "\033[95m"
RESET = "\033[0m"
BOLD = "\033[1m"

# -------------------- Loading the game ------------------
narrate("""loading 5%
loading 15%
loading 25%
loading 45%
loading 55%
loading 75%
loading 85%
loading 95%
Loading complete!""")

narrate(RED + "\nWelcome to.....\n" + RESET)

# Intro (used a website to convert text into ascii art.) - ascii.eu
narrate(RED + """
 ▄▄▄        █████▒▄▄▄█████▓▓█████  ██▀███   ██▓     ██▓  ▄████  ██░ ██ ▄▄▄█████▓     ██████  █    ██  ██▀███   ██▒   █▓ ██▓ ██▒   █▓ ▄▄▄       ██▓    
▒████▄    ▓██   ▒ ▓  ██▒ ▓▒▓█   ▀ ▓██ ▒ ██▒▓██▒    ▓██▒ ██▒ ▀█▒▓██░ ██▒▓  ██▒ ▓▒   ▒██    ▒  ██  ▓██▒▓██ ▒ ██▒▓██░   █▒▓██▒▓██░   █▒▒████▄    ▓██▒    
▒██  ▀█▄  ▒████ ░ ▒ ▓██░ ▒░▒███   ▓██ ░▄█ ▒▒██░    ▒██▒▒██░▄▄▄░▒██▀▀██░▒ ▓██░ ▒░   ░ ▓██▄   ▓██  ▒██░▓██ ░▄█ ▒ ▓██  █▒░▒██▒ ▓██  █▒░▒██  ▀█▄  ▒██░    
░██▄▄▄▄██ ░▓█▒  ░ ░ ▓██▓ ░ ▒▓█  ▄ ▒██▀▀█▄  ▒██░    ░██░░▓█  ██▓░▓█ ░██ ░ ▓██▓ ░      ▒   ██▒▓▓█  ░██░▒██▀▀█▄    ▒██ █░░░██░  ▒██ █░░░██▄▄▄▄██ ▒██░    
 ▓█   ▓██▒░▒█░      ▒██▒ ░ ░▒████▒░██▓ ▒██▒░██████▒░██░░▒▓███▀▒░▓█▒░██▓  ▒██▒ ░    ▒██████▒▒▒▒█████▓ ░██▓ ▒██▒   ▒▀█░  ░██░   ▒▀█░   ▓█   ▓██▒░██████▒
 ▒▒   ▓▒█░ ▒ ░      ▒ ░░   ░░ ▒░ ░░ ▒▓ ░▒▓░░ ▒░▓  ░░▓   ░▒   ▒  ▒ ░░▒░▒  ▒ ░░      ▒ ▒▓▒ ▒ ░░▒▓▒ ▒ ▒ ░ ▒▓ ░▒▓░   ░ ▐░  ░▓     ░ ▐░   ▒▒   ▓▒█░░ ▒░▓  ░
  ▒   ▒▒ ░ ░          ░     ░ ░  ░  ░▒ ░ ▒░░ ░ ▒  ░ ▒ ░  ░   ░  ▒ ░▒░ ░    ░       ░ ░▒  ░ ░░░▒░ ░ ░   ░▒ ░ ▒░   ░ ░░   ▒ ░   ░ ░░    ▒   ▒▒ ░░ ░ ▒  ░
  ░   ▒    ░ ░      ░         ░     ░░   ░   ░ ░    ▒ ░░ ░   ░  ░  ░░ ░  ░         ░  ░  ░   ░░░ ░ ░   ░░   ░      ░░   ▒ ░     ░░    ░   ▒     ░ ░   
      ░  ░                    ░  ░   ░         ░  ░ ░        ░  ░  ░  ░                  ░     ░        ░           ░   ░        ░        ░  ░    ░  ░
""" + RESET, 0.001)

# Displays player health, how much damage they take (after a fight or from hunger etc.), and how much they heal (after seeing a nurse or eating etc.)
hp = 100
max_hp = 100
vince_hp = 100
vince_max_hp = 100   #note to myself: add this to bug tracker before deadline.


def show_hp():
    # Display players health during a fight or if they just need to see their hp.
    narrate(RED + f"Your health stands at: {hp}/{max_hp}" + RESET)


def take_damage(amount):
    global hp
    hp = max(0,hp - amount)
    show_hp()


def heal(amount):
    global hp
    hp = min(max_hp,hp + amount)
    show_hp()


def show_character_hp(character_name , character_hp, colour=RED):
    narrate(colour + f"{character_name} HP: {character_hp} \n")


# Inv functions
inventory = []


def add_item(item):
    # Adds item to inv
    inventory.append(item)  # adds the item
    narrate(f"You now have {item}!\n")



def remove_item(item):
    # Removes item from inv
    if item in inventory:
        inventory.remove(item)  # removes a item
        narrate(f"You dropped {item}!\n")
    else:
        narrate(f"{item} isn't in your inventory, did you drop it somewhere?\n")



def show_inventory():
    # Displays inv
    narrate("\nHere's your inventory:\n" + RESET)
    if inventory:
        for item in inventory:
            narrate(GREEN + f"{item}\n" + RESET)
    else:
        narrate("Your inventory is empty, go scavenge some items!\n")


# -------------------- Zombie fight functions--------------------
def fight_zombie(player_hp, zombie_hp, player_attack, zombie_attack, weapon):  # fight zombie solo

    # Handles a zombie fight with basic combat mechanics
    narrate("A zombie has appeared. Get ready for a fight to the death! \n")



    player_health = player_hp
    zombie_health = zombie_hp
    # different verbs for attacks if player decides to use a different weapon.
    if weapon == "makeshift knife":
        attack_word = "stabbed"
    elif weapon == "baseball bat":
        attack_word = "swung your bat"
    elif weapon == "rusty revolver":
        attack_word = "shot"
    elif weapon == "shovel":
        attack_word = "hit with your shovel"
    else:
        attack_word = "punched"



    while player_health > 0 and zombie_health > 0:
        narrate(f"Your HP: {player_health}  Zombie HP: {zombie_health}\n")
        action = input("Type (1) To attack!!!")
        # player decides to fight the zombie
        if action == "1":
            damage = random.randint(2, player_attack)
            zombie_health -= damage

            # e.G you shot the zombie for 15 damage!
            narrate(f"You {attack_word} the zombie for {damage} damage!\n")

            if zombie_health > 0:
                z_damage = random.randint(1, zombie_attack)
                player_health -= z_damage
                attacks = [f"Zombie scratches you for {z_damage} damage!",
                           f"Zombie punches you for {z_damage} damage!",
                           f"Zombie kicks you for {z_damage} damage!",
                           f"Zombie lunges at you for {z_damage} damage!"]
                narrate(random.choice(attacks) + "\n")


        else:
            narrate("You hesitated! Try again.\n")

        # when player health reaches 0 whilst in a fight the game will automatically end, putting a player back at the start.
        if player_health <= 0:
            narrate("You died.\n")
            quit()

        # zombie has been killed. you have survived! Well done!
        elif zombie_health <= 0:
            narrate("Zombie killed.\n")
            return


def fight_zombie_duo(player_hp, vince_starting_hp, zombie_hp, player_attack, vince_attack, zombie_attack,weapon,):  # fight zombie with vince endgame




    narrate("A zombie has appeared, get ready to fight. \n")

    player_health = player_hp
    vince_health = vince_starting_hp #reminder for myself: error when trying to call vince health - put in bug tracker.
    zombie_health = zombie_hp
    vince_life = True



    # different verbs for attacks if player decides to use a different weapon
    if weapon == "makeshift knife":
        attack_word = "stabbed"

    elif weapon == "baseball bat":
        attack_word = "swung"

    elif weapon == "rusty revolver":
        attack_word = "shot"

    elif weapon == "shovel":
        attack_word = "hit with your shovel"

    else:
        attack_word = "punched"


    while player_health > 0 and zombie_health > 0:
        narrate(f"Your HP: {player_health} Vince HP: {vince_health} Zombie HP: {zombie_health}\n")
        action = input("Type (1) To attack! Be careful!\n ")
        # player decides to fight

        if action == "1":
            damage = player_attack
            zombie_health -= damage

            # e.g. you shot the zombie for 15 damage!
            narrate(f"You {attack_word} the zombie for {damage} damage!\n")


            if vince_alive:
                vince_damage = vince_attack
                zombie_health -= vince_damage
                vince_attack = [f"Vince elbows the zombie for {vince_damage} damage!"
                                
                               f"Vince knees the zombie for {vince_damage} damage!"
                                
                               f"Vince uppercuts the zombie for {vince_damage} damage!"
                                
                               f"Vince throws the zombie off of him for {vince_damage} damage!"
                                
                               f"Vince stabs the zombie for {vince_damage} damage!"
                                
                               f"Vince shoots the zombie for {vince_damage} damage!\n"
                                
                               f"Vince hits the zombie with the butt of his gun for {vince_damage} damage!\n"]
                narrate(random.choice(vince_attack) + "\n")


            if zombie_health > 0:
                z_damage =  zombie_attack
                if vince_alive:
                    target = random.choice(["you", "vince"])
                else:
                    target = "you"#personal note: Add to bug tracker: When Vince dies in fight it kept him in the combat loop.


                if target == "you":
                    player_health -= z_damage
                    narrate(f"Zombie grabs you with it's sharp claws piercing your chest, for {z_damage} damage!\n")
                else:
                    vince_health -= z_damage
                    narrate(f"The zombie scratches Vince, digging its claws deep into vince's thigh, for {z_damage} damage! \n")  #


        else:
            narrate("Invalid choice. Try again!\n")

        # when player health reaches 0 whilst in a fight the game will automatically end, putting a player back at the start.
        if player_health <= 0:
            narrate("You died, Better luck next time!\n")
            quit()



        elif vince_health <= 0 and vince_life:
            narrate("Vince has died! Avenge him!")
            vince_life = False
            vince_health = 0

        # zombie has been killed. you have survived!
        elif zombie_health <= 0:
            if vince_alive:
                narrate("Zombie killed, Congratulations!\n")

            else:
                narrate("Zombie killed. You avenged Vince!\n")
            return

#personal note: Add to bug tracker: Attack phrases were not working the way I expected them to, fix: using (random.choice(attack)
# -------------------- Game intro --------------------
name = input("\n\nPlease state your name: ").strip()
age = input("What is your age? ").strip()

if int(age) >= 13:
    narrate(f"\nHello {name}, Welcome to Afterlight Survival. Good Luck.\n")
else:
    narrate("Sorry, you're too young to participate. Come back when you're older.\n")
    quit()

narrate(GREEN + "\n\n------------------Chapter 1: Pilot-------------------\n\n" + RESET)
narrate("""You've survived in hiding for ages.
Your body is weak... but hope hasn't left you.

You think of your uncle Vince, the man who fixed your bike and slipped you money behind your parents' backs.
Now just a memory. 

Days pass in a abandoned house deep into the city. One morning, metal clanks outside,
Too weak to fight, you hide in a corner.

Footsteps approach. A tall, bruised man enters...
He grabs your shirt then lowers the crowbar.
""", 0.08)

vince_speak("\nVince: Is that you, kid?\n")
narrate("That voice... it's familiar.\n")
vince_speak("Vince: It's me, Vince!\n")
speak(f"{name}: Vince? I can't believe it's you!\n")
narrate("He hugs you tight. You feel a sense of relief. You're safe, for now...\n")

vince_speak("""
Vince: Transports down. Roads are wrecked.
Vince: There's no way out, unless we move.
""")

speak(f"{name}: Then what do we do?\n")
vince_speak("Vince: We keep moving, That's is our only shot.\n")
speak(f"{name}: If you hadn't found me, would they have got me?\n")
vince_speak("Vince: Probably. But you're safe now.\n")
vince_speak("Vince: So, are you gonna fight to live, or give up?\n")

narrate("You pause... Thinking.\n", 0.09)

#  Fight or Flight
player_fight = False  # I used this boolean to determine weather the player decides to fight or flight, to separate paths.
while True:
    player_choice = input("\n\nVince: So, what's it gonna be kid? (fight or flight) ").strip().lower()
    if player_choice == "fight":
        speak(f"{name}: I'll do whatever it takes to live, even if I have to fight for it.")
        vince_speak("\nVince: That's the spirit, kid.\n")
        narrate("[You and Vince start scavenging for weapons and gear...]\n")
        player_fight = True
        break
    elif player_choice == "flight":
        speak(f"{name}: I... I just want to survive, not fight right now.\n")
        vince_speak("Vince: I understand. Stay close and watch your back.\n")
        break
    else:
        narrate(f"{player_choice} is not a valid choice. Please type 'fight' or 'flight'.\n")

narrate("\n\n-------------------chapter 2: Into The Unknown--------------------\n\n")
take_damage(60)  # player starts off injured

vince_speak(f"\n\n{name}, take these.\n")
narrate("\nVince gives you a\n")
add_item("Makeshift knife")
add_item("Flashlight")

get_robbed = False  # if you and vince keep all items

narrate("\nAs you and Vince advance through the city, you spot a tall figure, who appears to be another survivor.")

scene_running = True  # control flag used as I had an infinite loop after the fight with the man had ended.
while scene_running:
    encounter_choice = input(
        "\nDo you approach the man or keep moving? (Approach/Keep moving) ").strip().lower()  # strip and lower used incase the player misses a capital letter etc

    if encounter_choice == "approach":
        speak(f"{name}: Hey! Over here!\n")
        narrate("Vince grabs you quickly and pulls you behind a wall.\n")
        vince_speak("Vince: Shut up, kid... you better hope he didn't hear us.\n")

        speak(RED + "Random man: Who's there!!!\n")
        narrate("He charges with no fear and turns the corner, to see you and Vince hiding...\n")
        vince_speak("Vince: Get back!\n")
        narrate("The man aims his gun at Vince.\n")

        while True:  # used a while loop to ensure player puts a valid input - this can be seen within all my while loops.
            decision = input("Do you run or comply? (Run/Comply) ").strip().lower()
            if decision == "run":
                narrate("You try to run but the man grabs you and points the gun to your forehead.\n")
                break
            elif decision == "comply":
                narrate("You and Vince put your hands up.\n")
                break
            else:
                narrate(
                    f"{decision} is not valid. Type 'run' or 'comply'.\n")  # here the while loop can be seen used in action

        speak(RED + "Random man: Who the hell are you guys?\n")
        vince_speak("Vince: Easy there, partner. We're just trying to survive.\n")
        speak(RED + "Random man: I don't care. Drop your stuff and move!\n")
        narrate(GREEN + "What will you do?\n" + RESET)

        while True:
            fight_options = ["Run", "Drop items", "try to punch him", "Reach for your knife"]
            for i, fight_options in enumerate(fight_options,start=1):  # used enumerate after learning about it in a lesson - mainly to keep my code tidy and minimize error.
                print(i, fight_options)
            fight = input("Do you choose 1. Run / 2. Drop Items /  3. Try to punch him / 4. reach for your knife. ")
            if fight == "1":
                # First ending : Gone too soon - better luck next time !
                print("You choose to run.\n")
                narrate("The man grabs you by your shirt and shoots you...\n")
                take_damage(100)
                print("\n Secret Ending unlocked : Gone too soon.")
                input("\nType anything to quit.")
                quit()


            elif fight == "2":
                print("You drop your Makeshift knife, Flashlight.\n")
                remove_item("Makeshift knife")
                remove_item("Flashlight")
                narrate("You lose all your items. Unlucky...")
                get_robbed = True  # boolean is used to decide if the character keeps items or not.
                break

            elif fight == "3":
                print("You load up your punch to try and hit the man. But Vince grabs your arm...\n")
                vince_speak(f"It's not worth it {name}, he's armed. Calm down.\n")
                narrate(RED + f"Yeah, {name}, Try that again and you'll get shot!\n" + RESET)
                narrate("Your anger starts to build up, but you manage to control yourself...")
                narrate("You and vince both drop your items...")
                remove_item("Makeshift knife")
                remove_item("Flashlight")
                get_robbed = True
                break

            elif fight == "4":
                narrate("The man starts to pat down Vince...\n")
                narrate("You quickly reach for your Makeshift knife...\n")

                while True:
                    knife = input("Where do you choose to stab the man? 1. Neck / 2. leg? ")
                    if knife == "1":
                        narrate("You lunge at the man, with murderous intent.\n")
                        narrate(RED + "stabbing him in his neck...\n")
                        random_man_hp = 0
                        show_character_hp("Random man ", 0, RED)  # random man hp is a function I made used to display another characters hp - currently isn't working as it displays 0/0
                        vince_speak("\nVince: We gotta go, NOW!\n")
                        narrate(
                            "You and Vince run and dont look back, you flee deeper into the city. but luckily keeping all your items...")
                        get_robbed = False
                        break

                    elif knife == "2":
                        narrate("You lunge at the man, with murderous intent.\n")
                        narrate(RED + "Stabbing him in his leg.\n" + RESET)
                        narrate(
                            "The man drops to the ground, creating a opening for vince. Vince hits him in the head with a crowbar...\n")
                        print("The mans not dead, but he's severely injured..\n")
                        random_man_hp = 5
                        show_character_hp("Random man", 5, RED)
                        vince_speak("\nVince: We gotta go, NOW!\n")
                        narrate(
                            "You and Vince run and dont look back, you flee deeper into the city. but luckily keeping all your items...")
                        get_robbed = False  # player hasn't been robbed
                        break

                    else:
                        print(f"\n{knife} isn't a valid option. Please type '1' or '2'")

                break

            else:
                print(f"{fight} is not a valid option")

        scene_running = False  # closed to prevent infinite loops
        break

    elif encounter_choice == "keep moving":
        narrate("You and Vince continue walking through the city, avoiding danger.\n")
        vince_speak("Vince: We need to get you healed up; your health is deteriorating.\n")
        vince_speak("Vince: Lets keep heading to the safe point. There we can meet the nurse...")

        show_inventory()
        show_hp()

        scene_running = False
        break

    else:
        narrate(f"{encounter_choice} is not valid. Type 'approach' or 'keep moving'.\n")

narrate("""\nYou and Vince come across a abandoned graveyard...
The air is thick with decay, and the ground is filled with broken tombstones
what it could contain is a mystery...\n\n""")

#                                                 Chapter 3: Exploring the Graveyard
narrate(
    GREEN + "\n\n------------------------- Chapter 3: Exploring The Graveyard ---------------------------\n\n" + RESET)

show_inventory()
print()

vince_speak("Vince: Let's explore this graveyard, it may contain some info we need.\n")
narrate("You and Vince stop near the church, a putrid stench of rotting flesh fills the air...\n")
vince_speak("Vince: What is that smell...\n")
narrate("You gag, covering your mouth and nose with your shirt...\n\n")

fought_zombie = False

# do you want to explore the suspicious smell?
while True:
    explore = input("Do you explore the smell? (yes/no) ").strip().lower()

    if explore == "yes":
        narrate(
            "You follow the stench deeper into the church ruins, near the altar, a trapdoor is slightly opened with blood trailing down the steps.\n")
        vince_speak("Vince: This feels wrong, but it might be worth it.\n")
        speak(f"{name}: Should we check it out?\n")

        # Trapdoor encounter with a zombie
        while True:
            trapdoor_choice = input("Do you open the trapdoor and go down? (yes/no) ").strip().lower()

            if trapdoor_choice == "yes":
                narrate(
                    "\nYou pull the trapdoor open, stairs creak as you descend flashlight flickering...\nA Crawler zombie drags itself toward you.\n")
                vince_speak("Vince: Watch out!!!\n")

                # Combat option
                while True:
                    combat_choice = input("Do you fight or hide? (fight/hide) ").strip().lower()

                    if combat_choice == "fight":
                        narrate(RED + "\nThe crawler clamps onto your leg!\n" + RESET)
                        take_damage(15)  # take 15 damage

                        # player_hp and zombie hp
                        if "Makeshift knife" in inventory:
                            zombie_fight = input("Do you choose to use your Makeshift knife?")
                            if zombie_fight.lower() == "yes":
                                fight_zombie(20, 20, 30, 10, "makeshift knife")
                            else:
                                fight_zombie(20, 20, 8, 5, "fists")
                                vince_speak("Vince: You should have used your knife, that was close.")

                        else:
                            fight_zombie(20, 20, 8, 5, "fists")
                        vince_speak("Vince: Great job kid, I'm proud of you.\n")
                        fought_zombie = True
                        break

                    elif combat_choice == "hide":
                        narrate("You hide; Vince finishes the zombie off with a metal pipe.\n")
                        vince_speak(
                            "Vince: Next time fight first. I'll let you off this time with a warning since you're already injured.\n")
                        fought_zombie = False
                        break

                    else:
                        narrate(f"{combat_choice} is not valid. Try again.\n")

                # chest behind zombie den containing loot - only accessible if you fight the zombie without Vince's help and if you survive the fight
                narrate("You spot a wooden chest behind the zombie's den.\n")
                narrate("You open the chest to find a rusted revolver, loaded with three bullets...\n")
                add_item("-rusty revolver")
                break

            elif trapdoor_choice == "no":
                narrate("You step away; some doors are better left closed.\n")
                vince_speak("Vince: Maybe some secrets die better in the dark.\n")
                break

            else:
                narrate(f"{trapdoor_choice} is not valid. Try again.\n")
        break
        # player chooses to not explore (meet the priest)
    elif explore == "no":
        narrate("You and Vince continue scavenging the church.\n")
        vince_speak("Vince: Hey kid, take this...\n")
        narrate("Vince hands you a shovel.\n")
        add_item("shovel")
        priest_speak("Hey! who's there?\n")
        narrate("A priest emerges from the shadows, gripping onto a crucifix.\n")
        priest_speak("Priest: You shouldn't be here, this place is cursed.\n")
        vince_speak("Vince: We're just passing through, We mean no harm.\n")
        priest_speak("Priest: Beware the undead, they walk among us.\n")
        priest_speak("Come with me, I can help you both.\n")

        priest = input("Do you follow the priest? (yes/no) ").strip().lower()
        if priest == "yes":
            narrate("You and Vince follow the priest to a hidden room filled with supplies.\n")
            add_item("Crucifix")
            add_item("Holy water")
            add_item("First aid kit")
            priest_speak("Priest: Take these, they will help you survive.\n")
            vince_speak("Vince: Thanks, priest. We owe you one.\n")
            narrate("You and Vince leave the church, feeling better prepared for the journey ahead...\n")
            priest_speak("Priest: May God be with you both. If you ever need help. Feel free to return.\n")
            narrate(
                "Both these holy items have great uses. The crucifix can be used to scare away certain zombies, and the holy water can be used to heal 10 hp.\n")
            narrate("Use these as you may wish...\n")


        else:
            narrate("You and Vince decide to leave the priest behind, not trusting him.\n")
            vince_speak("Vince: Some people are better left alone.\n")
            speak(f"{name}: Maybe he had stuff we could have needed?.\n")
            vince_speak("Vince: Maybe, but I don't trust him. Let's keep moving.\n")

        fought_zombie = False
        break

    else:
        narrate(f"{explore} is not valid. Please type 'yes' or 'no'.\n")

#                                                       Chapter 4
narrate(GREEN + "--------------------------- Chapter 4: The Safe Point -----------------------------\n\n" + RESET)

# Show current inventory and health
show_inventory()
show_hp()
print()

# moving toward the safe point
narrate("\nYou and Vince continue moving towards the safe point, bruised and battered.\n")
vince_speak("Vince: Only 1 mile left to go, you alright kid?\n")

# dialogue depending on whether player fought the zombie or not
if fought_zombie:
    speak(f"{name}: Yeah, legs still in serious pain from that crawler.\n")
    vince_speak("Vince: Understandable. Once we reach the safe point, we'll have you checked up on.\n\n")
else:
    speak(f"{name}: Yeah, feeling pretty good, thanks for all of this Vince, I don't know how I'll repay you.\n")
    vince_speak("Vince: No problem kiddo, just don't die on me.\n")
    speak(f"{name}: Same goes to you Vince.\n\n")

# Arriving at the safe point
narrate("You and Vince advance to the safe point.\n")
narrate(GREEN + "45 minutes of painful walking later...\n" + RESET)
narrate("You and Vince finally arrive at the safe point.\n")
narrate("Vince: Finally. here we go kid.\n")

# exploring the hallways
narrate("The hallways are quiet, eerie, but strangely calming after all the madness.\n")
narrate("You find a safe corner to rest and check your supplies.\n")
show_inventory()
vince_speak("\nVince: We made it, Lets get you to the nurse.\n")
narrate("You and Vince go to the nurse's room, she sits there, silently...\n")

speak(f"{name}: Hey, I'm {name}, I was hoping you could help me.\n")
# first encounter with nurse
nurse_speak("I'll be with you in a moment.\n")
narrate("""You sit down, waiting nervously...\n""")

heal(20)

narrate("\nYou feel a bit better, but the road ahead is still long and unpredictable...\n")

vince_speak("Vince: Thanks, nurse. We owe you one.\n")

narrate("The nurse nods, her expression unreadable.\n")
narrate("Nurse: Take this, You'll thank me later.\n")

add_item("Syringe")
# used a website that converts images into ascii art - ascii.eu
print("""                                                                                         

           :            :                                                                           
          ::           :                                                                            
         ::.:.        :.                                                                            
         :..:::::. :::::.                                                                           
        ::::::::...:::::::::                                                                        
      .::-::::::..::::::::::::::                                                                    
     .: .::::-::::::..:...:::::::.::                                                                
     ..      ::::::::::....::...:.:..::.                                                            
               :::::::::::::...:--...::+.::.                                                        
                :::::::::::::::......:-..:::.+.                                                     
               ::.:::::::::::::::::...........:=...                                                 
              ::      ::::::::::::::#...........:-.::-.                                             
              :           :::::::::+::::::=.......+...=-:..                                         
                             .::::-.::::::#......:.....:@.:.::                                      
                                 .:::::::::::.:-==..........:::=::                                  
                                     .:::::::::.+::::... ....:..-:::::                              
                                         ..::....:::.-%::.. ....::--##%+=-                          
                                             :::...:::::..::%....:::€€€€€€                          
                                                 ::::..::::...:::-...###%-                          
                                                     ::.....::::::##%:..:::..                       
                                                         ::::::::##%###*-:+-.                       
                                                             :::*#%###=--===-=+-.                   
                                                                 :-*%-  .....+*+-+                  
                                                                               ....=-               
                                                                                       :-.          
                                                                                           :-        
                                                                                               .
                                                                                                   .    
""", )

# added more speaking from here on out to give the story more complexity, and to improve the plot (depending on your choices).
vince_speak("Vince: Wow, thanks nurse.\n")
speak(f"{name}: Thank you, nurse. I appreciate it.\n")
narrate("You and Vince leave the nurse's room, feeling a bit more hopeful...\n")
vince_speak("Vince: Let's find a safe spot to rest for the night.\n")
narrate("You and Vince find a quiet corner, away from the main area.\n")
vince_speak("Vince: Get some rest. Tomorrow, we plan our next move.\n")

narrate(
    GREEN + "-------------------------------------24 Restless hours go by...-----------------------------------\n\n" + RESET)

narrate("Vince wakes you up.\n")
vince_speak("Vince: Time to move, kid. We can't stay here too long.\n")
narrate("You and vince pack up your items and prepare to leave the safe point...\n")
vince_speak("Vince:Before we go, Lets get some weapons and food.\n")
narrate("You and Vince head to the armory and supply room...\n")
add_item("Baseball bat")
add_item("First aid kit")
add_item("Bottled water")
show_inventory()
show_hp()
print()
vince_speak("Vince: Let's head out, stay close and watch your back.\n")
narrate("You and vince head deeper into the city, ready to face whatever comes next...\n")

# Chapter 5 - The Fork in the Road
vince_alive = True  #check vince status
narrate(
    GREEN + "------------------------------ Chapter 5: The fork in the road ------------------------------\n\n" + RESET)
narrate("After a few hours of walking, you and Vince reach a fork in the road.\n")
narrate("To the left, you see smoke rising from a nearby building. To the right, a quiet street leads towards an old train station, it may contain supplies.\n")

# Player choice - left or right
choice = input("Do you go (1) left towards the smoke or (2) right towards the train station? (1/2?) ").strip()

# You go left toward the smoke
if choice == "1":
    narrate("""You and Vince head towards the smoke, cautiously approaching the building.
As you get closer, you see its a small convenience store, probably looted but maybe something useful is there?\n""")
    vince_speak("Vince: Let's check it out, but be careful.\n")
    narrate("You and Vince enter the store, searching through the shelves.\n")
    add_item("Batteries")
    add_item("Energy bar")
    narrate("Suddenly, you hear a noise from the back room...\n")
    vince_speak("Vince: Stay alert, kid. We don't know what's in there.\n")
    narrate("You and Vince cautiously approach the back room, ready for anything...\n")

    # Check if player has crucifix first
    if "crucifix" in inventory:
        narrate("You grip the crucifix tightly, hoping it will protect you...\n")
        narrate("As you enter the back room, a zombie lunges at you.\n")
        narrate("You hold up the crucifix, and the zombie jumps back, hissing before retreating into the shadows.\n")
        vince_speak("Vince: Damn, that was close. Good thinking with the crucifix.\n")
        narrate("The crucifix has scared away the zombie, allowing you to search the back room safely.\n")
        narrate("You find some useful supplies in the back room.\n")
        add_item("Medkit")
        add_item("Flashlight batteries")
        add_item("Flashlight")

    # 70% chance of a zombie encounter (only if no crucifix)
    elif random.random() < 0.7:
        narrate("A zombie lunges at you from the shadows!\n")

        if "rusty revolver" in inventory:
            weapon_choice = input(
                "Do you want to use your Baseball bat or Makeshift knife? or your revolver? (1/2/3?) ").strip()
        else:
            weapon_choice = input("Do you want to use your Baseball bat or Makeshift knife? (1/2?) ").strip()

        if weapon_choice == "1":
            fight_zombie(65, 70, 45, 20, "baseball bat")
        elif weapon_choice == "2":
            fight_zombie(65, 70, 40, 20, "makeshift knife")
        elif weapon_choice == "3" and "rusty revolver" in inventory:
            fight_zombie(65, 70, 50, 20, "rusty revolver")
            narrate("You use the revolver to shoot the zombie, but now you're out of bullets.\n")
            remove_item("rusty revolver")
        else:
            narrate("You hesitate, the zombie takes advantage and attacks you.\n")
            take_damage(10)
            fight_zombie(55, 70, 18, 20, "fists")

    else:
        narrate("Luckily, The back room is empty, but you find some useful supplies.\n")
        add_item("Bandages")
        add_item("Flashlight batteries")
        add_item("Flashlight")

    narrate(
        GREEN + "Your backpack is now full. If you would like to add more items, find a bigger backpack or drop another item.\n" + RESET)
    narrate("You and Vince leave the store, ready to continue your journey...\n")

# You go right toward the train station
elif choice == "2":
    narrate("You and Vince walk towards the train station, the area is scarily quiet.\n")
    vince_speak("Vince: Stay close kid. This place gives me the creeps.\n")
    narrate("As you approach the station, you hear a noise from the waiting room...\n")
    narrate("Suddenly, a group of zombies emerge from the shadows!\n")

    if "rusty revolver" in inventory:
        weapon_choice = input(
            "Do you want to use your Baseball bat or Makeshift knife? or your revolver? (1/2/3?) ").strip()
    else:
        weapon_choice = input("Do you want to use your Baseball bat or Makeshift knife? (1/2?) ").strip()

    if weapon_choice == "1":
        fight_zombie(65, 50, 45, 7, "baseball bat")
    elif weapon_choice == "2":
        fight_zombie(65, 50, 40, 7, "makeshift knife")
    elif weapon_choice == "3" and "rusty revolver" in inventory:
        fight_zombie(65, 50, 50, 7, "rusty revolver")
        narrate("You use the revolver to shoot the zombie, but now you're out of bullets.\n")
        remove_item("rusty revolver")
    else:
        narrate("You hesitate, the zombie takes advantage and attacks you.\n")
        take_damage(10)
        fight_zombie(55, 50, 18, 7, "fists")

        # After first fight, more zombies appear
    narrate("You catch your breath after the fight, but suddenly more zombies appear!\n")

    if "rusty revolver" in inventory:
        weapon_choice= input("Do you want to use your Baseball bat or Makeshift knife? or your revolver? (1/2/3?) ")
    else:
        weapon_choice= input("Do you want to use your Baseball bat or Makeshift knife? (1/2?) ")

    if weapon_choice == "1":
        fight_zombie(65, 70, 45, 20, "baseball bat")
    elif weapon_choice == "2":
        fight_zombie(65, 70, 40, 20, "makeshift knife")
    elif weapon_choice == "3" and "rusty revolver" in inventory:
        fight_zombie(65, 70, 50, 20, "rusty revolver")
        narrate("You use the revolver to shoot the zombie, but now you're out of bullets.\n")
        remove_item("rusty revolver")
    else:
        narrate("You hesitate, the zombie takes advantage and attacks you.\n")
        take_damage(10)
        fight_zombie(55, 70, 18, 20, "fists")

    vince_speak("I need a little help over here!\n")
    narrate(GREEN + "Vince is currently fighting off two zombies...\n" + RESET)
    help_vince = input("Do you help Vince? (yes/no) ").strip().lower()

    if help_vince == "yes":
        narrate("You rush to Vince's aid, prepared to put your life on the line\n")
        if "rusty revolver" in inventory:
            weapon_choice = input(
                "Do you want to use your Baseball bat or Makeshift knife? or your revolver? (1/2/3?) ").strip()
        else:
            weapon_choice = input("Do you want to use your Baseball bat or Makeshift knife? (1/2?) ").strip()

        if weapon_choice == "1":
            fight_zombie(65, 70, 45, 20, "baseball bat")
        elif weapon_choice == "2":
            fight_zombie(65, 70, 40, 20, "makeshift knife")
        elif weapon_choice == "3" and "rusty revolver" in inventory:
            fight_zombie(65, 70, 50, 20, "rusty revolver")
            narrate("You use the revolver to shoot the zombie, but now you're out of bullets.\n")
            remove_item("rusty revolver")
        else:
            narrate("You hesitate, the zombie takes advantage and attacks you.\n")
            take_damage(10)
            fight_zombie(55, 70, 18, 20, "fists")

        show_character_hp("Vince",  15, CYAN)
        narrate(GREEN + "You successfully help Vince fight off the zombies but Vince is badly injured...\n" + RESET)
        vince_speak("Vince: kid... use the syringe, hurry...\n")
        narrate("You quickly use the syringe on Vince, stabilizing him...\n")

        show_character_hp("Vince",20, CYAN)
        vince_speak("Vince: Thanks kid, I owe you my life...\n")
        speak(f"{name}: On your feet Vince, we're in this together, I'd never let you die on me.\n")
        remove_item("Syringe")
        narrate(GREEN + "Vince is badly injured, but alive...\n" + RESET)
        narrate("You and Vince leave the train station, ready to continue your journey...\n")
        vince_alive = True

    else:
        narrate("You decide to stay back, letting Vince handle the situation alone.\n")
        narrate(GREEN + "Vince kills both zombies, but was sliced through his throat by the zombies claw...\n" + RESET)
        vince_hp = 5
        show_character_hp("Vince",5, CYAN)
        narrate("Vince falls to the ground, screaming in pain...\n")
        speak(f"{name}: Vince! No, stay with me!\n")
        vince_speak("Vince: It's too late for me kid.... but not for you\n")
        narrate("He grabs your arm, his grip is weak...\n")
        vince_speak("Vince: You have to keep going... for both of us, for our family... for me...\n")
        speak(f"{name}: I can't leave you here, Vince. Please, we can find help together.\n")
        vince_speak("Vince: You have to... I can't make it... I'm sorry kid...\n")
        narrate("With that, Vince takes his last breath, his body going limp in your arms...\n")
        speak(f"{name}: No... Vince, please don't leave me...\n")
        speak(f"{name}: I promise you, I'll survive... for both of us...\n")
        narrate(GREEN + "Vince has died...\n" + RESET)
        vince_alive = False
        narrate(
            "You take one last look at your uncle Vince, in deep regret that you didn't help him. But you eventually gather the strength to leave and move on with your journey...\n")
        add_item("Vince's dog tag")

else:

    narrate("Invalid choice. Please restart and choose 1 or 2.\n")

if vince_alive:
    narrate(GREEN + "You and Vince continue your journey together, stronger than ever...\n" + RESET)
    vince_speak("Vince: Thanks for having my back, kid. I owe you one, you've really proven yourself.\n")
    speak(f"{name}: Always, Vince. This is all cause' of you\n")
else:
    narrate(
        GREEN + "You continue your journey alone, carrying the weight of Vince's death on your shoulders...\n" + RESET)
    speak(f"{name}: I won't let your death be in vain, Vince. I'll survive, for both of us.\n")

# chapter 6
narrate(
    GREEN + "---------------------------------- Chapter 6: Echoes of the city  ----------------------------------\n\n" + RESET)

if vince_alive:  # path for if vince survives - chapter 5 + You meet Maya
    narrate("""You walk for hours, the sun begins to set, 
You and Vince find a safe spot to rest for the night, away from the main road...\n""")
    vince_speak("Vince: We made it this far, but now, how are we gonna make it out of the city alive?.\n")
    speak(f"{name}: I don't know Vince, but I do know one thing... I won't give up. Not now, not ever.\n")
    vince_speak("Vince: That's the spirit, Tomorrow we head east, out of this hell of a city.\n")
    speak(f"{name}: What about all of the zombies in the streets?\n")
    vince_speak("They'll be treated as zombies, killed and forgotten. Goodnight kid.\n")
    narrate("""You and Vince settle in for the night, the fire crackling softly...
As you drift off to sleep, you can't help but wonder what tomorrow will bring...\n""")

    vince_speak("Vince: Rise and shine kid, eat some food. big day ahead of us today...\n")
    maya_speak(
        "maya: Hey kid, im maya, a friend of vince's. I have intel on how to get us out this city. im gonna be helping out you and vince.\n")
    speak(f"{name}: hello maya im {name}. Good to see you.\n")
    narrate("Vince hands you a bottle of water and an energy bar.\n")
    narrate("You eat the energy bar and drink the water, feeling a bit more energized.\n")
    remove_item("Bottled water")
    remove_item("Energy bar")
    heal(10)
    vince_speak("\nVince: Let's get going, we have a long way to go.\n")
    narrate("You and Vince pack up your items and prepare to leave, gathering whatever items you can...\n")
    add_item("Map")
    vince_speak("Vince: This map should help us navigate through the city.\n")

    travel_choice = input(
        "Do you want to (1) head towards the safe point for supplies or (2) explore the city for supplies? (3) head to the church to talk to the priest (1/2/3?) ").strip()
    if travel_choice == "1":
        narrate("You and Vince decide to head towards the safe point for supplies...\n")
        narrate("You have fast travelled to the safe point...\n")
        maya_speak("Heyy Vince! Long time no see, how you doing?\n")
        vince_speak("Maya! its been ages, im doing good, how about you?\n")
        maya_speak(
            "Im doing good too, listen Vince, this kid looks like he could use some help, mind if I take a look at him?\n")
        vince_speak("Sure, go ahead Maya, I trust you.\n")
        narrate("Maya takes you to the nurse's room, she sits there, silently...\n")
        speak(f"{name}: Hey, I'm {name}, I was hoping you could help me.\n")
        # second encounter with nurse
        nurse_speak("I'll be with you in a moment.\n")
        narrate("The nurse checks your wounds, cleans them, and applies bandages\n")
        heal(15)
        narrate("\nYou feel a bit better, but the road ahead is still long and uncertain...\n")
        narrate("The nurse gives you a first aid kit, to help you in the future.\n")
        add_item("First aid kit")
        vince_speak("Vince: Thanks, nurse. We owe you one.\n")
        narrate("You and vince head towards the supplies room, ready to gear up, maya comes with you.\n")
        supplies = input("Do you want to take weapons with you, or food? (weapons/food) ").strip().lower()
        if supplies == "weapons":
            add_item("Shotgun")
            add_item("12 shotgun shells")
            add_item("Machete")
            narrate("You take shotgun, 12 shotgun shells, and a machete.\n")
            add_item("shotgun")
            add_item("Machete")
            add_item("12 shotgun shells")
            narrate("Vince takes a baseball bat and a AK47.\n")
            narrate("You maya and vince leave the safe point, ready to continue your journey...\n")
            maya_speak("Maya: Before we go, may i ask what is it you guys are trying to achieve?\n")
            vince_speak(
                "We're just trying to make it out of this city alive, today we head east, into unknown territory.\n")
            maya_speak("Maya: Mind if i come with you guys?\n")
            vince_speak("Vince: Its dangerous out there maya, are you sure about this?\n")
            maya_speak("Maya: Hell yeah, i have nothing to lose. Might as well die while trying\n")
            vince_speak("Feel free to come along, we could use your help out there...\n")
            narrate("You maya and vince leave the safe point, ready to continue your journey...\n")
            maya = True

        elif supplies == "food":
            add_item("Canned food x3")
            add_item("Bottled water x2")
            add_item("Energy bar x2")
            narrate("You take 3 canned food, 2 bottled water, and 2 energy bars.\n")
            narrate("Vince takes 2 canned food, 1 bottled water, and 1 energy bar.\n")
            maya_speak("Maya: Before we go, may i ask what is it you guys are trying to achieve?")
            vince_speak(
                "We're just trying to make it out of this city alive, today we head east, into unknown territory.")
            maya_speak("Maya: Mind if i come with you guys?")
            vince_speak("Vince: Its dangerous out there maya, are you sure about this?")
            maya_speak("Maya: Hell yeah, i have nothing to lose. Might as well die while trying")
            vince_speak("Feel free to come along, we could use your help out there...")
            narrate("You maya and vince leave the safe point, ready to continue your journey...\n")
            maya = True
        else:
            narrate(
                "The supplies room is empty, you, vince and maya leave the safe point, ready to continue your journey...\n")

    # you decide to travel around the city for supplies
    elif travel_choice == "2":
        narrate("You maya and Vince walk through the city, searching for supplies...\n")
        narrate(
            "You come across an abandoned apartment building, the door is locked, but a window is smashed open...\n")
        vince_speak("Vince: Let's check it out, but be careful.\n")
        narrate("You and Vince enter the building, searching through the rooms...\n")
        add_item("Canned food x2")
        add_item("Bottled water")
        add_item("Kitchen knife")
        remove_item("Makeshift knife")
        narrate("You find 2 canned food, 1 bottled water, and a kitchen knife.\n")
        narrate("Suddenly, you hear a noise from another room...\n")

        room_choice = input("Do you want to (1) investigate the noise or (2) leave the building? (1/2?) ").strip()
        if room_choice == "1":
            narrate("You maya and Vince cautiously approach the room, ready for anything...\n")
            narrate("three crawlers lunges at you from the shadows, luckily ones already injured...\n")
            vince_speak("Get the injured one, I'll take the other!\n")
            maya_speak("Maya: I got this one!\n")
            if "rusty revolver" in inventory:
                weapon_choice = input("Do you want to use your Kitchen knife or your revolver? (1/2?) ").strip()
                if weapon_choice == "1":
                    fight_zombie(50, 30, 40, 20, "kitchen knife")
                elif weapon_choice == "2":
                    fight_zombie(65, 25, 50, 20, "rusty revolver")
                    narrate("You use the revolver to shoot the zombie, but now you're out of bullets.\n")
                    remove_item("rusty revolver")
                else:
                    narrate("You hesitate, the zombie takes advantage and attacks you.\n")
                    take_damage(10)
                    fight_zombie(55, 20, 18, 20, "fists")
            else:
                weapon_choice = input("Do you want to use your Kitchen knife or your fists? (1/2?) ").strip()
                if weapon_choice == "1":
                    fight_zombie(65, 70, 40, 20, "kitchen knife")
                elif weapon_choice == "2":
                    fight_zombie(55, 70, 18, 20, "fists")
                else:
                    narrate("You hesitate, the zombie takes advantage and attacks you.\n")
                    take_damage(10)
                    fight_zombie(55, 70, 18, 20, "fists")
            narrate("You maya and Vince leave the building, ready to continue your journey...\n")
        elif room_choice == "2":
            narrate("You maya and Vince decide to leave the building, not wanting to risk it...\n")
            narrate("You maya and Vince leave the building, ready to continue your journey...\n")
        else:
            narrate("You maya and Vince decide to leave the building, not wanting to risk it...\n")
            narrate("You maya and Vince leave the building, ready to continue your journey...\n")

    # you decide to go see the priest
    elif travel_choice == "3":
        if "crucifix" in inventory and "holy water" in inventory:
            narrate("You maya and Vince decide to head to the church to talk to the priest...\n")
            narrate("You maya and Vince walk through the city, eventually coming to a stop at the church...\n")
            vince_speak("Vince: Let's check it out, but be careful.\n")
            priest_speak("Priest: Hey! good to see you both.\n")
            vince_speak("Vince: Hey priest, its been a while, how you doing?\n")
            priest_speak("Priest: I'm doing good, thanks for asking. What brings you both here?\n")
            speak(f"{name}: We were hoping you could help us out, we need supplies and maybe some guidance.\n")
            priest_speak("Priest: Who is this beautiful lady you brought with you?")
            maya_speak("\nMaya: Shut up, or ill kill you.\n")
            vince_speak("Vince: Just give us some supplies please.")
            priest_speak("Priest: Of course, come with me.\n")
            narrate("The priest takes you maya and Vince to a hidden room filled with supplies...\n")
            priest_speak("Priest: Take what you need, and be careful out there.\n")
            add_item("Canned food x3")
            add_item("bandages x2")
            priest_speak("priest: Before you both go, let me pray for you.\n")
            narrate("The priest prays for you maya and Vince, giving you both a sense of calm and protection...\n")
            priest_speak("Priest: May God be with you three. If you ever need help. Feel free to return.\n")
            speak(f"{name}: Thank you, priest. We appreciate it.\n")
            vince_speak("Vince: Thanks, priest. We owe you one.\n")
            narrate("You and Vince leave the church, feeling better prepared for the journey ahead...\n")

        else:

            narrate("You maya and Vince decide to head to the church to talk to the priest...\n")
            narrate("You maya and Vince walk through the city, eventually coming to a stop at the church...\n")
            vince_speak("Vince: Let's check it out, but be careful.\n")
            priest_speak("Priest: Hey! good to see you both again.\n")
            vince_speak("Vince: Hey priest, its been a while, how you doing?\n")
            priest_speak("Priest: I'm doing good, thanks for asking. What brings you both here?\n")
            speak(f"{name}: We were hoping you could help us out, we need supplies and maybe some guidance.\n")
            priest_speak("Priest: Who is this beautiful lady you brought with you?")
            maya_speak("Maya: Shut up, or ill kill you.\n")
            vince_speak("Vince: Just give us some supplies please.")
            priest_speak("Priest: Of course, come with me.\n")
            narrate("The priest takes you maya and Vince to a hidden room filled with supplies...\n")
            priest_speak("Priest: Take what you need, and be careful out there.\n")
            add_item("Canned food x3")
            add_item("bandages x2")
            priest_speak("priest: Before you both go, let me pray for you.\n")
            narrate("The priest prays for you maya and Vince, giving you both a sense of calm and protection...\n")
            priest_speak("Priest: May God be with you three. If you ever need help. Feel free to return.\n")
            speak(f"{name}: Thank you, priest. We appreciate it.\n")
            vince_speak("Vince: Thanks, priest. We owe you one.\n")
            narrate("You and Vince leave the church, feeling better prepared for the journey ahead...\n")




    else:
        narrate("Invalid choice. You and Vince decide to head towards the safe point for supplies...\n")

        narrate("You and Vince decide to head towards the safe point for supplies...\n")
        narrate("You have fast travelled to the safe point...\n")
        maya_speak("Heyy Vince! Long time no see, how you doing?\n")
        vince_speak("Maya! its been ages, im doing good, how about you?\n")
        maya_speak(
            "Im doing good too, listen Vince, this kid looks like he could use some help, mind if I take a look at him?\n")
        vince_speak("Sure, go ahead Maya, I trust you.\n")
        narrate("Maya takes you to the nurse's room, she sits there, silently...\n")
        speak(f"{name}: Hey, I'm {name}, I was hoping you could help me.\n")
        # second encounter with nurse
        nurse_speak("I'll be with you in a moment.\n")
        narrate("The nurse checks your wounds, cleans them, and applies bandages\n")
        heal(15)
        narrate("\nYou feel a bit better, but the road ahead is still long and uncertain...\n")
        narrate("The nurse gives you a first aid kit, to help you in the future.\n")
        add_item("First aid kit")
        vince_speak("Vince: Thanks, nurse. We owe you one.\n")
        narrate("You and vince head towards the supplies room, ready to gear up, maya comes with you.\n")
        supplies = input("Do you want to take weapons with you, or food? (weapons/food) ").strip().lower()
        if supplies == "weapons":
            add_item("Shotgun")
            add_item("12 shotgun shells")
            add_item("Machete")
            narrate("You take shotgun, 12 shotgun shells, and a machete.\n")
            narrate("Vince takes a baseball bat and a AK47.\n")
            narrate("You maya and vince leave the safe point, ready to continue your journey...\n")
        elif supplies == "food":
            add_item("Canned food x3")
            add_item("Bottled water x2")
            add_item("Energy bar x2")
            narrate("You take 3 canned food, 2 bottled water, and 2 energy bars.\n")
            narrate("Vince takes 2 canned food, 1 bottled water, and 1 energy bar.\n")
            narrate("You maya and vince leave the safe point, ready to continue your journey...\n")
            vince_alive = True


# path if vince dies
else:
    narrate(
        "you prepare to go back to the safe point to rest for the night, you need to get healed up and you need food\n")
    narrate("As you walk, the sun begins to set, casting an orange glow over the ruined city...\n")
    speak(f"{name}: I don't know how I'm gonna make it out of the city alive.")
    narrate("You feel a deep anger inside of you, determined to survive, no matter the cost...\n")

    narrate(GREEN + " 3 hours pass You finally arrive at the safe point, exhausted and hungry...\n" + RESET)
    take_damage(10)  # player takes damage from exhaustion and hunger
    narrate("You enter the safe point, but it's not what you expect...\n")
    narrate(RED + "A hoard of zombies are outside. Battling against the survivors of the safe point...\n" + RESET)
    narrate("""The survivors are lead by a woman named maya, a strong woman, and also a friend of vince's
    She spots you and rushes over, pulling you to safety...\n""")

    maya_speak("Maya: You need to get out of here, now!\n")
    speak(f"{name}: No! i'll help you!\n")
    maya_speak("Maya: Come on then! Quick!\n")
    maya_speak("Maya: take this!\n")
    add_item("Mp5 Submachine gun")
    add_item("30 bullets")
    narrate("Maya hands you an mp5 submachine gun, loaded with 30 bullets...\n")
    print("""                                 
                                                                                         %%#        
                            ####%#                                           :           %%%        
                            @@%%%#                                          %%#          :+#*        
                    %%%%%%%%%@%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%@%##       
   +*#%%%%%%%###*  %%%%%%%%@@%%%%%%%%%%%%%%%%%%@%##%%%@%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%#%%%@@@*       
   ####%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%@%@@@@%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%####@%@***+++  
   *###*###%%%%%%@@%%@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@%%@%%%%%%%%%%%%%%%#######%%%####@@@##+###========££@£$£@$
   *###%%%%%%%%%%%@%%@@%%%%@@@@@@@@@@@@@@@@@@@@@@@@@%@%%%%%@%######%%%%%%%%%%%%%%%%%%%%%#           
   *##%%%%-      *%%%@%@%%%%%%%%%#%#%%#%####%%%#%%#%#%%%%%* %%%%%%%%%%%#+=-                         
   *###%#        *%%.%%%%%#%%%#%##%%%#%#%%%%%%##%%@@%%%%%*.                                         
   #####+                    +%###%%%%*%###%%%%#%%@%#%%%#%@                                         
  =#####                      #%%%%%%%+=##%%%###%%#%@%%%=%+                                         
  *####%#:                    ##%%%%%%  %#     %* .  ####*%                                         
 .%#%##%%                    ####%##%=  #     =+  *  :###*#=                                        
   *%%=                    -%####%%%#   +#    #       ###+*#                                        
                          ######%%%%££########        :###*#=                                       
                         #####%#%%%                    ###**#                                       
                        ##*####%%%                     .###+%*                                      
                       #####%%%%%                       *#####=                                     
                          ####%%                         ####%#                                     
                             %%#                          ###+*#                                    
                                                           ###+##                                   
                                                           =###*%#                                  
                                                            +###*%#                                 
                                                             +##%*%#                                

                                                                """)

    # You meet maya, vince's friend
    narrate("You and maya help the survivors fight off the zombies...\n")
    maya_speak("Watch out!!!\n")
    narrate(RED + "A zombie breaks through the barricade, lunging at you and scratching you\n" + RESET)
    take_damage(20)
    fight_zombie(45, 75, 60, 20, "rusty revolver")
    narrate(GREEN + "You successfully help fend off the zombies, but you are badly injured...\n" + RESET)
    maya_speak("Maya: Thanks for your help, kid. Lets get you healed...\n")

    # Encounter 2 with nurse
    narrate("Maya takes you to the nurse's room, she sits there, silently...\n")
    speak(f"{name}: Hey, I'm {name}, I was hoping you could hel-\n")
    nurse_speak("Nurse: Wheres vince.")
    speak(f"{name}: He... he didn't make it. I'm sorry...\n")
    nurse_speak("Vince: Tell me how he died.\n")
    speak(f"{name}: he was pierced in his neck by a crawler\n")
    nurse_speak("Nurse: Sorry for your loss kid.\n")
    narrate("The nurse takes a sample of your blood and you seem to be clean.\n")
    narrate("She bandages your wounds and cleans them\n")
    heal(20)
    speak("Thanks nurse.\n")
    nurse_speak("Nurse: Alright now be on your way.\n")

    # ending 3 - join maya, and fight the mutant zombie
    maya_speak("Maya: Wait!\n")
    maya_speak("Maya: You can stay with us, we could use someone like you.\n")
    speak(f"{name}: I... I don't know what to say.\n")
    speak(f"{name}: Alright, I'll join you.\n")
    maya_speak("Maya: Great, welcome to the group.\n")
    narrate("You join maya and the survivors, finding a new sense of purpose..\n")
    maya_speak("Hey, if its not to much... can i ask what happened to Vince?\n")
    narrate("You bawl your fists, and tell her everything that happened.\n")
    speak(f"{name}: He... he didn't make it. I'm sorry...\n")
    maya_speak("Maya: I'm sorry kid, I know how much he meant to you.\n")
    speak(f"{name}: Yeah... he was like a father to me.\n")
    maya_speak("Maya: He was a good man. I'm sorry you had to lose him.\n")
    speak(f"{name}: That's the reason im here. I need to survive and make it out this city.\n")
    maya_speak("Maya: That's why were here for you, welcome to the afterlight survival crew.\n")
    narrate("You and maya head to the main area, ready to plan your next move...\n")

narrate("----------------Final chapter: Memories of the city...----------------\n\n")

if vince_alive:
    speak(f"{name}: I think we should go west, i have a good feeling about this.\n")
    vince_speak("Vince: You may be right kid, lets head west\n")
    maya_speak("Alright! lets move.\n")
    narrate("You all head west.\n")
    narrate("After a couple hours of walking, The night grows dark. You know what that means... \n")
    vince_speak("Vince: This is starting to get risky. We need to move fast.\n")
    narrate("A loud crash and scream comes from behind a building.\n")
    maya_speak("Maya: What was that!\n")
    speak(f"{name}: That noise... it didn't sound normal...\n")
    vince_speak("Vince: WATCH OUT!\n")
    narrate("A large rock is hurled in your direction.\n")
    narrate("You dodge the rock, avoiding all damage, but maya is hit.\n")
    show_character_hp("Maya ", 20, RED)
    maya_speak("\nMaya: Agh! It's a mutant!\n")
    print("""             
     %%%#%%%%%#%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%     
     %%%%#%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%     
     %%%#%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%==------=%%%%%%%%%%%%%%%%%%%#%%%%%%%%%%%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%=---------====---=+=--%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%%%%%%%%%%%%=+=*==+**+++*=+++==++++-==---%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%     
     #%%%%%%%%%%%%%%%%%%%%%%%%%%=+=--==-=+#=+*++=++##+==-------===%%%%%%%%%%%%%%%%%%%%%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%%%%%%%%++=*+##=+=++==*#=+===*+=======++=+-=+%%%%%%%%%%%%%%%%%%%%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%%%%--====+%*=%%*=#+=+==+#*#%%*=-===-=++#+++**%%%%%%%%%%%%%%%%%%%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%+===**+*+*#@@%%@*=##++===*===#*%##=#=+======#%%%%%%%%%%%%%%%%%%%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%***+%##++*##%@@#*++++#%#*+#*+++===+#===--=====+%%%%%%%%%%%%%%%%%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%%#%#%%##++=*#%*=*+==+=*+@%#%%%***+++*+++++++*===%%%%%%%%%%%%%%%%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%%%++*#+++#%#%===========**%%%#*#####%%######%#+**%%%%%%%%%%%%%%%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%%###%*+=*%%%%##++#%###*===+++%#####+**%#%%%%%++***%%%%%%%%%%%%%%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%%%%%%%%@#@@%%%%%%%#===####=++=**#*+#**+=#+#*%%%##*%%%%%%%%%%%%%%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%%%%%%%%#%@%@@%#*==+%%%*++#*%+*%**%%**%##*+***#%##%==%%%%%%%%%%%%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%%%%%@@@@@@@@@@@@+=*%***#++#*%%%#@#%@@@#%@%%%%##%%*+=+=%%%%%%%%%%%%%%%%%#     
     %%%%%%%%%%%%%%%%%%%#%@@%%%%@%@@@%@%@@+#%**#@@%###%@@@%%%@@%%%%%#%*#++++++%%%%%%%%%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%%%%%%#%#%###%#%**%%%%++@@@%#%%#%@@@%%%%@@@@@%%#**+++***#%%%%%%%%%%%%%#%%     
     %%%%%%%%%%%%%%%%%%%%#%@@%*%%@@@%#%@@#*%@@@###@@%@@@@%%#*#***##@@@%#***+**@%%%%%%%%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%%%##%%@@@@@@@%%%@%%@@@@@@@@@@@@%%%%%%*++*%@%%%%#%@%**###%%%%%%%%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%%*#%%@%%%%%#%%%@#%@@@@@%%@@@%%%%%%%%%#+**#%%%##*%#*%*****%%%%%%%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%*%%%%%%@@@%##%%#%%%##%@@@@@@%%%%%%%%%##%***%%%@***%###***++#%%%%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%%%%#*%#%%@@*#%##%@@@@@%%%%%%%%%%%%%%%%%%@@@+*%%@%****+**+*=+**#%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%%%%%%%%%%@%%%%@%%%%@@@%%####%%%%%%%%%%%%%%%%%%*+*#=+*=+*=+==**#*%%%%%%%%     
     %%%%%%%%%%%%%%%%%%%%%%%%%%@@%%@@@@%@@@%%%%%%%%##%%%%%%%%%%%%%%%#%#%+*=++++==+++*##%%%%%%##     
     %%%%%%%%%%%%%%%%%%%%%%%%###%%@@@%@@@@@%#%%#*###@%%%%%%%%%%%%%%%%%%#%+=+===+++++#%%%%%%%%%%     
     %%%%%#%%%%%%%%%%%%%%%%%***#%%%%@@%@%@%%#%****+#%%%%%%%%%%%%%%%%%%%%%*+=+=++##%#%%%%%%%%%%#     
     %%%%%%%%%%%%%%%%%%%%%%*****%#@%@@@@@@%@##+++#****#%%%%%%%%%%%%%%%%#++=+**%@@@@@%%%%%%%%%#%     
     %%%%%%%%%%%%%%%%%%%%****#####%%%%@@%%@##*++#*++***#%%%%%%%%%%%%%%%*+*##**#**#%@%@%%%%%%%%%     
     %%%%%%%%%%%%%%%%%%#***######%%%%@@%%%%%#*+*++++**#*%%%%%%%%%%%%%+++#==*++#%%@@@%%%%%%%%%%%     
     %%%#%%%%%%%%%#%%%%**##%####%%%@@@%%%%@##**++++***##%%%%%%%%%%%+++**++++**@@%%%%%%%%%%%%%%%     
     %%%#%%%%%%%%%%%%%%%%%%####%%@@@@%%%%%%#%##**+***###%%##%##%%%#+++++++##*@%%%%%%%%%%%%#%#%#     
     ##%#%%%%#%%%%%%%%%@%%#%#%%%@@@##%#%###%#%%*#****#%##########**%++*++#%@@#%%%%%%%%%%%######     
     ###################%%%%%%@@#%%##%#####%###%%######%#########*#**+*+##@%%##################     
     ##################%%@@@@@@#***+#%####%%%%##%%%%%@%##########@%%*+*+#%#**#%################     
     ##################%@@@@@%%%%####%%%%%%%%%@%%###%#%+%%%%%%%%%%###%%%%@#%#*%################     
     #####################@@@@@@@%%%%%%%%%%%%#%@%%####%#%#%%%%%%%#%###%#@##**+**###############     
     ####################%##@@@@@@@@@@%%%%%%%%%%@%@%@%@@@%%%%%%%**##%#*##@@@@@#*###############     
     ####################%#%%%%%@@@@@@*%%%%%%%%%%@@@@@@@@%%%%%%#*+*%#**##@@@@@@###%%%%#########     
     ###################%%%%%%%%#@@@@@%%%%%%%%%%%%%@@@@@@%%%%%##*#**####%@@@@@@%@##%%%%%#######     
     #################%%%%%%%#####%%@@@%%%%%%%%%%%%@@@@@@%%%%%#*#*######%%%%@@@@%%@%%%%%%%#%%##     
     ##############%#%%%%%%*###*###%@@@@%%%%%%%%%%%%@@@%###%%%%%%%%#***###%%%@@@%%%%%%%%%#%%%%%     
     ###############%%%%%#*######%#%@@%%%%%%%%%%%%%#%%%###%%%%%@@%@@@%%%%%%%%@@@%%%%%%#%%%%%#%#     
     #*##########%%%%%%%%%***#%@@@%%%%%%%%%%%%%%%%#%#%###*@%%%%%@@@@@@@@@%%%%%@@%%%%%%%%%%%%%##     
     #######%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%#######**%%%%%%%@%@%%@%%%%%%%@%%%%%%#%%%%%####     
     ###%#%%%#%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%##%#%#%*#%%%%%%%%%@%%@%%%%%%%%%%%%%%%%%%%%####     
     ##%%%%%%%%%%%%%%%%%%%%%%%%%%%%#%%%%%%%%%%%%%*#%#%#%#@%%%%%%%%%@%%%%#%%%%%%%%%%%%%%%%%##%##     
     #%%#%##%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%#%%%%%%%%%%%%%%%%%%%@@@%%%@@@@%%%%%%%%%%%%%%######     
     ##%%%#%%%%%%%%%%%%%%%%%%%%%%%%%%%%#%%%%%%%%%%%%%%%%%%%%%%%%%%@@%@@@%@@%%%%%%%%%%%%%%%%####     
     ###%#%#%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%@@%@@@@%@@%%%%%%%%%%%%%###     """)
    narrate("You must fight the mutant. Theres no running from this one...\n")
    if "shotgun" in inventory:
        fight_zombie_duo(80, 45, 150, 60, 65, 36, "rusty revolver")
    # rusty revolver uses attack verb shoot - which can be used with any gun, but shotgun does more damage.
    else:
        fight_zombie_duo(80, 56, 150, 48, 65, 36, "rusty revolver")

    # vince sacrifices himself to help you. ending 1 - neutral ending
    speak(f"{name}: VINCE!!! NO")
    narrate("\nVince has sacrificed himself to help you kill the zombie...\nmaya is hurt. and only has one medkit.\n"
            "You must move, you MUST get out the city.\n")
    narrate("The mutant zombies stench attracts zombies from all over the city. If you don't act quick your dead...\n")
    maya_speak("maya: LETS MOVE! NOW!\n")
    narrate("You and maya run as fast as you can, you can smell the stench of zombies coming from all over.\n")
    narrate(
        "At the edge of the city are exfiltration helicopters, they are unable to enter the city due to the amount of zombies...\n")
    maya_speak("maya: We're close! keep moving! dont let vince die in vain!!!\n")
    narrate("You limp, but you dont give up. your heart feels heavy but the adrenaline weighs heavier.\n")
    maya_speak("Maya: HEY! EXPO!! come and take us!!\n")
    narrate("You and maya get into the helicopter, you cant help but break down crying over vince's death.\n")
    speak(f"{name}: Please! go and save him!\n")
    maya_speak(
        "Kid, hes gone. He did this for you! he wanted you to live a normal life even if it meant he couldn't! Dont let him down kid.\n")
    narrate("You and maya fly out of the city. Never forgetting Vince's sacrifice...\n\n")
    narrate(
        "-----------------------------------The End, you made it safely out the city (neutral ending)-----------------------------")
    narrate("\n\n\nThank you for playing Afterlight survival!")
    time.sleep(30)
    quit()


else:
    while True:  # Maya and you both survive, carrying vince's wish on your shoulders - ending 2, good ending
        last_battle = input("Do you head north or east? north/east ")
        if last_battle == "north":
            narrate(
                "You and Maya decide to head north. The air smells of ash and smoke, the sky glowing orange from the fires burning across the city.\n")
            maya_speak("Maya: This place is falling apart. we need to find a way out before its too late.\n")
            narrate(
                "You both walk through the empty streets, bodies of the infected scattered everywhere. The silence is almost peaceful, until the ground starts shaking.\n")
            speak(f"{name}: What the hell was that?\n")
            narrate("A loud roar echoes through the ruins. Not human. Not even close.\n")
            maya_speak("Maya: Oh no... that's not just any zombie... run!")
            narrate(
                "Before you can react, a massive creature crashes through a nearby wall. Its huge, mutated beyond recognition. Flesh hanging from its arms, eyes glowing bright red.\n")
            narrate("You ready your weapon. Theres no turning back now.\n")
            narrate("The mutant zombie charges towards you. Maya and her crew open fire, yelling over the chaos.\n")
            if "shotgun" in inventory:
                fight_zombie(90, 180, 55, 38, "shotgun")
            else:
                fight_zombie(90, 180, 50, 38, "rusty revolver")

            narrate(
                "The mutant lets out one last deafening roar before collapsing to the ground. The streets fall silent again.\n")
            maya_speak("Maya: Is everyone okay!?")
            speak(f"{name}: Yeah... yeah I think so. Its finally over.")
            narrate(
                "The sound of rotor blades fills the air. You look up — a helicopter circles above, shining a bright light down at you.\n")
            maya_speak("Maya: Expo! Were here! We made it!\n")
            narrate(
                "You wave frantically, the light blinding but warm. A rope ladder drops down. One by one, you all climb aboard.\n")
            narrate(
                "As the helicopter rises, the city burns beneath you. The fires, the screams, the chaos — all getting smaller, quieter.\n")
            speak(f"{name}: We did it... we actually made it out.\n")
            maya_speak("Yeah... but at what cost.\n")
            narrate(
                "You look out the window. The skyline fades into the clouds. For a moment, you swear you can see Vince standing in the streets below, watching over you.\n")
            speak(f"{name}: Ill never forget you, Vince... thank you.\n")
            narrate(
                "The helicopter flies off into the dawn. The world may never be the same, but at least you survived.\n\n")
            narrate(
                "-----------------------------------The End, you and Maya made it out alive (good ending)-----------------------------")
            narrate("\n\n\nThank you for playing Afterlight survival.")
            time.sleep(30)
            quit()


        # maya and vince both die. Only you make it out. ending 3 - good ending.
        elif last_battle == "east":
            narrate("You and Maya decide to head east. The city looks quieter that way... too quiet.\n")
            maya_speak("Maya: I dont like this... feels wrong.")
            narrate(
                "You move through the narrow alleyways, stepping over burnt corpses and broken glass. A cold wind cuts through the silence.\n")
            speak(f"{name}: Maybe the evacuation point is this way. We have to try.\n")
            maya_speak("If we die out here, at least its trying.\n")
            narrate(
                "The two of you move slowly through the fog. Then you hear it — that sound again. Heavy breathing. Wet footsteps. The ground trembles beneath your feet.\n")
            narrate(
                "Out of the smoke, a hulking shadow appears. Its arms twisted, skin stretched and torn. Its another mutant, even worse than the last one.\n")
            maya_speak("Maya: Oh god... no. Not again.\n")
            narrate("You raise your weapon, hands shaking. Theres no escape now.\n")
            if "shotgun" in inventory:
                fight_zombie(80, 200, 55, 42, "shotgun")
            else:
                fight_zombie(80, 200, 45, 42, "rusty revolver")

            narrate(
                "\nThe mutant thrashes and screams, but its not enough. Maya is thrown back against a wall, her head slamming hard. She doesnt get back up.\n")
            speak(f"{name}: MAYA!!! GET UP!!\n")
            narrate(
                "You keep shooting until the gun clicks empty. The mutant collapses. Everything goes quiet again... too quiet.\n")
            narrate("You crawl over to Maya. Shes not breathing. The medkit in her backpack is soaked in blood.\n")
            speak(f"{name}: No... no, please... not again.\n")
            narrate("""The sound of helicopter blades breaks through the silence. You look up, tears in your eyes, and see the exfiltration helicopter hovering above the city.\n")
            You stand, waving your arms desperately. They see you. The ladder drops.
            You climb, your body numb, your heart heavier than ever.
            As the city fades below, you glance down one last time. The streets are filled with smoke and bodies. vince. Maya. All gone.\n""")
            speak(f"{name}: Im sorry... I couldn't save you.\n")
            narrate("""The helicopter turns towards the horizon. You stare out the window, empty. The firelight reflecting in your eyes.
            Even though you made it out alive... it doesnt feel like you did.\n\n""")
            narrate(
                "-----------------------------------The End, you escaped the city... alone (bad ending)-----------------------------")
            narrate("\n\n\nThank you for playing Afterlight survival.")
            time.sleep(30)
            quit()


