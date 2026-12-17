import random
import time
#import color

def Fighting_turn(player1_armour, player1_hp, weapon_min, weapon_max, weapon_block, fiende_armour, fiende_hp, fiende_skada, player1_stamina, player1_staminadrain):
    running = True
    turn = True
    döda_datorn = 10
    while turn:
        attack_or_block = input("\nType attack to attack \nAnd block to block \n ").lower()
        weapon_damage = random.randint(weapon_min,weapon_max)
        weapon_block = 10
        if player1_stamina >0:
            if attack_or_block == "attack" or attack_or_block == "a":
                sigma = weapon_damage / (fiende_armour/10)
                fiende_hp = fiende_hp-sigma
                Liv_kvar = fiende_skada / player1_armour
                player1_hp = player1_hp-Liv_kvar
                player1_stamina = player1_stamina - player1_staminadrain
                print(" \n"*2)
                print("-"*30)
                print(f"din skada \033[31m{sigma}\033[0m")
                print(f"fiendens liv \033[34m{fiende_hp}\033[0m")
                print(f"ditt liv \033[36m{player1_hp}\033[0m")
                print(f"stamina kvar \033[32m{player1_stamina}\033[0m")
                print("-"*30)
            elif attack_or_block == "block" or attack_or_block == "b":
                Liv_kvar = fiende_skada/weapon_block
                player1_hp = player1_hp-Liv_kvar
                player1_stamina = player1_stamina + 25
                print(" \n"*2)
                print("-"*30)
                print(f"ditt liv \033[36m{player1_hp}\033[0m")
                print(f"fiendens liv \033[36m{player1_hp}\033[0m")
                print(f"din stamina \033[32m{player1_stamina}\033[0m")
                print("-"*30)
            else:
                print("")
            if player1_hp <=0 and fiende_hp <= 0:
                print (" Hur dog du och fienden bra jobbat\nstarta om")
                time.sleep(10)
                while True:
                    döda_datorn = döda_datorn *99999
                    sigma = random.randint(1,6)
                    if sigma == 1:
                        print(f"\033[91m{döda_datorn}")
                    elif sigma == 2:
                        print(f"\033[92m{döda_datorn}")
                    elif sigma == 3:
                        print(f"\033[93m{döda_datorn}")
                    elif sigma == 4:
                        print(f"\033[94m{döda_datorn}")
                    elif sigma == 5:
                        print(f"\033[95m{döda_datorn}")
                    elif sigma == 6:
                        print(f"\033[96m{döda_datorn}")
                    else:
                        print(f"\033[97m{döda_datorn}")
                    if döda_datorn == 1:
                        break
            elif fiende_hp <= 0:
                running = False
                turn = False
                print ("\n\033[33mdu vann grattis\033[0m")
                return player1_hp,min,max,weapon_block,player1_stamina,player1_stamina_drain
            elif player1_hp <=0:
                print("\ndu dog starta om")
                time.sleep(10)
                while True:
                    döda_datorn = döda_datorn *99999
                    sigma = random.randint(1,6)
                    if sigma == 1:
                        print(f"\033[91m{döda_datorn}")
                    elif sigma == 2:
                        print(f"\033[92m{döda_datorn}")
                    elif sigma == 3:
                        print(f"\033[93m{döda_datorn}")
                    elif sigma == 4:
                        print(f"\033[94m{döda_datorn}")
                    elif sigma == 5:
                        print(f"\033[95m{döda_datorn}")
                    elif sigma == 6:
                        print(f"\033[96m{döda_datorn}")
                    else:
                        print(f"\033[97m{döda_datorn}")
                    if döda_datorn == 1:
                        break
                running = False
                turn = False
 
                running = False
                turn = False
            else:
                running = True
                turn = True
        else:
            player1_stamina = player1_stamina + 50
            player1_hp = player1_hp-fiende_skada
            print(" \n"*2)
            print("-"*30)
            print(f"\ndin stamina tog slut \ndin nuvarande stamina är {player1_stamina}")
            print(f"ditt liv \033[36m{player1_hp}\033[0m")
            print(f"fiendens liv \033[34m{fiende_hp}\033[0m")
            print("-"*30)
def power_pickup(player1_hp, weapon_min, weapon_max, weapon_block, player1_stamina):
    print("\n \033[31mHp\033[0m \n \033[34mWeapon Damage\033[0m \n \033[32mWeapon Block\033[0m \n \033[33mStamina\033[0m \n ")
    player1_hp
    weapon_min and weapon_max
    weapon_block
    player1_stamina
    global multiply
    while True:
        powerup = input("witch powerup will you choose ").lower()
        multiply = multiply +1
        if powerup == "hp" or powerup == "1":
            player1_hp = player1_hp * multiply
            print (f"Ditt liv {player1_hp}")
            return player1_hp,min,max,weapon_block,player1_stamina,player1_stamina_drain
        elif powerup == "weapon damage" or powerup == "2":
            weapon_max = weapon_max * multiply
            weapon_min = weapon_min * multiply
            print(f"din skada {weapon_min, weapon_max}")
            return player1_hp,min,max,weapon_block,player1_stamina,player1_stamina_drain
        elif powerup == "weapon block" or powerup == "3":
            weapon_block = weapon_block * multiply
            print(f"din block {weapon_block}")
            return player1_hp,min,max,weapon_block,player1_stamina,player1_stamina_drain
        elif powerup == "stamina" or powerup == "4":
            player1_stamina = player1_stamina * multiply
            print(f"din stamina {player1_stamina}") 
            return player1_hp,min,max,weapon_block,player1_stamina,player1_stamina_drain
        else:
            print("try again")


# Startvärdena väljer du själv.

multiply = 1

game_stats = {
    "player1": {
        "hp": 100,
        "armour": 100,
        "stamina": 100,
    },
    "fiende1": {
        "name": "Kirk",
        "hp": 50,
        "armour": 25,
        "stamina": 50,
        "skada": 5,
    },
    "fiende2": {
        "name": "Jens.First phase",
        "hp": 100,
        "armour": 25,
        "stamina": 100,
        "skada": 15,
    },
    "fiende3": {
        "name": "david",
        "hp": 200,
        "armour": 25,
        "stamina": 200,
        "skada": 20,
    },
    "fiende4": {
        "name": "Tiger 2",
        "hp": 500,
        "armour": 100,
        "stamina": 1,
        "skada": 100,
    },
    "fiende5": {
        "name": "mbt",
        "hp": 10000,
        "armour": 250,
        "stamina": 1,
        "skada": 250,
    },
    "fiende6": {
        "name": "Jens. last phase",
        "hp": 25000,
        "armour": 1000,
        "stamina": 1,
        "skada": 1000,
    },
}
weapons_list = [
    {
        "name": "rocket launcher",
        "damage": (250, 500),
        "block": 0,
    },
    {
        "name": "katana",
        "damage": (5, 200),
        "block": 15,
    },
    {
        "name": "laser beam",
        "damage": (10000, 100000),
        "block": 100,
    },
    {
        "name": "stick",
        "damage": (-1000, 1000),
        "block": 0,
    },
    {
        "name": "water gun",
        "damage": (0, 100),
        "block": 5,
    },
    {
        "name": "l3.33",
        "damage": (100000000, 1000000000),
        "block": 100000000,
    },
]
player1_hp = 100
player1_stamina = 100

# Ditt första kort börjar här.

gamename = ("Gladiator battle")
print("-"*20)
print (gamename)
player_1 = input("player name...")

print("""\nweapons\n\033[35mrocket launcher\033[0m 🦄\n\033[30mkatana\033[0m 🙈\n\033[31mlaser beam\033[0m 👌\n\033[34mstick\033[0m 🪾 \n\033[36mwater gun\033[0m 🔫\n""")

chosen_weapon = None

while chosen_weapon == None:
    Choice = input ("type a weapon name ").lower()
    for weapon in weapons_list:
        if weapon["name"] == Choice:
            chosen_weapon = weapon
            break
        else:
            print("weapon not found ")


if chosen_weapon:
    print(f"You chose: {chosen_weapon['name']}")
    min, max = chosen_weapon["damage"]
    print(f"minimum skada {min},maximal skada {max}")
    weapon_block = chosen_weapon["block"]
else:
    print("Weapon not found!\n")

print("""\narmour\n\033[32mLight armour\033[0m\n\033[33mmedium armour\033[0m\n\033[31mHeavy armour\033[0m\n""")

while True:
    armour = input(f"{player_1} choose armour...").lower()
    if armour == ("light armour") or armour == ("light") or armour ==("1"):
        player1_armour = 0
        player1_stamina_drain = 0
        print(f"{player_1} armour {player1_armour} stamina drain {player1_stamina_drain}")
        break
    elif armour == ("medium armour") or armour == ("medium") or armour == ("2"):
        player1_armour = 2.5
        player1_stamina_drain = 25
        print(f"{player_1} armour {player1_armour} stamina drain {player1_stamina_drain}")
        break
    elif armour == ("heavy armour") or armour == ("heavy") or armour == ("3"):
        player1_armour = 5
        player1_stamina_drain = 50
        print(f"{player_1} armour {player1_armour} stamina drain {player1_stamina_drain}")
        break
    else:
        print("you typed incorectly try again")

print("\nPress enter to start")
input()
print()
print (game_stats["fiende1"])
print (f"{player_1}\n , ditt hp är {player1_hp}\n , din armour är {player1_armour}\n , din stamina är {player1_stamina}\n , din stamina drain är {player1_stamina_drain}\n , din minimala skada är {min} \n , din maximala skada är {max}")

Fighting_turn(player1_armour,player1_hp, min, max, weapon_block, 25, 50, 5, player1_stamina, player1_stamina_drain)
player1_hp,min,max,weapon_block,player1_stamina,player1_stamina_drain = power_pickup(player1_hp, min, max, weapon_block, player1_stamina,)

print()
print (game_stats["fiende2"])
print (f"{player_1}\n , ditt hp är {player1_hp}\n , din armour är {player1_armour}\n , din stamina är {player1_stamina}\n , din stamina drain är {player1_stamina_drain}\n ")

Fighting_turn(player1_armour,player1_hp, min, max, weapon_block, 25, 100, 15, player1_stamina, player1_stamina_drain)
player1_hp,min,max,weapon_block,player1_stamina,player1_stamina_drain = power_pickup(player1_hp, min, max, weapon_block, player1_stamina,)

print()
print (game_stats["fiende3"])
print (f"{player_1}\n , ditt hp är {player1_hp}\n , din armour är {player1_armour}\n , din stamina är {player1_stamina}\n , din stamina drain är {player1_stamina_drain}\n ")

Fighting_turn(player1_armour,player1_hp, min, max, weapon_block, 25, 200, 20, player1_stamina, player1_stamina_drain)
player1_hp,min,max,weapon_block,player1_stamina,player1_stamina_drain = power_pickup(player1_hp, min, max, weapon_block, player1_stamina,)

print()
print (game_stats["fiende4"])
print (f"{player_1}\n , ditt hp är {player1_hp}\n , din armour är {player1_armour}\n , din stamina är {player1_stamina}\n , din stamina drain är {player1_stamina_drain}\n ")

Fighting_turn(player1_armour,player1_hp, min, max, weapon_block, 100, 500, 100, player1_stamina, player1_stamina_drain)
player1_hp,min,max,weapon_block,player1_stamina,player1_stamina_drain = power_pickup(player1_hp, min, max, weapon_block, player1_stamina,)

print()
print (game_stats["fiende5"])
print (f"{player_1}\n , ditt hp är {player1_hp}\n , din armour är {player1_armour}\n , din stamina är {player1_stamina}\n , din stamina drain är {player1_stamina_drain}\n ")

Fighting_turn(player1_armour,player1_hp, min, max, weapon_block, 250, 10000, 250, player1_stamina, player1_stamina_drain)
player1_hp,min,max,weapon_block,player1_stamina,player1_stamina_drain = power_pickup(player1_hp, min, max, weapon_block, player1_stamina,)

Fighting_turn(player1_armour,player1_hp, min, max, weapon_block, 1000, 25000, 1000, player1_stamina, player1_stamina_drain)
player1_hp,min,max,weapon_block,player1_stamina,player1_stamina_drain = power_pickup(player1_hp, min, max, weapon_block, player1_stamina,)

print()
print (game_stats["fiende6"])
print (f"{player_1}\n , ditt hp är {player1_hp}\n , din armour är {player1_armour}\n , din stamina är {player1_stamina}\n , din stamina drain är {player1_stamina_drain}\n ")
print("du har potensial för mer\n")


print("Du van\n Men till vilket pris \n Du ser allt våld runtikring dig...")
if player_1 == "sigm":
    print("\n Nu du ska dö\n Du blir inkastad i en fight slåss, eller starta om")
    print("\n fiende liv: 100000000000 \n fiende skada: 100000000000 \n fiende armour: 0")
    Fighting_turn(player1_armour,player1_hp, min, max, weapon_block, 100000000000, 100000000000, 1, player1_stamina, player1_stamina_drain)
    print("""
             \  O  /
              \ | /
               \|/
                |
               / \.
              /   \. 
~~~~~~~~~~~~~~~~~""")
    print("du lyckades \n bra jobbat")
    
else:
    print("\n Kommer det någonsin att sluta... \n Eller kommer du att fastna för alltid... \n Farväl")
time.sleep(20)
sigma = 4
döda_datorn = 200
while True:
    döda_datorn = döda_datorn *99999
    sigma = random.randint(1,6)
    if sigma == 1:
        print(f"\033[91m{döda_datorn}")
    elif sigma == 2:
        print(f"\033[92m{döda_datorn}")
    elif sigma == 3:
        print(f"\033[93m{döda_datorn}")
    elif sigma == 4:
        print(f"\033[94m{döda_datorn}")
    elif sigma == 5:
        print(f"\033[95m{döda_datorn}")
    elif sigma == 6:
        print(f"\033[96m{döda_datorn}")
    else:
        print(f"\033[97m{döda_datorn}")