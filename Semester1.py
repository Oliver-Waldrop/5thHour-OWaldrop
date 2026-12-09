#Name: Oliver Waldrop
#Class: 5th Hour
#Assignment: Semester Project 1

import random, time


#Due to weird time travelling circumstances beyond explanation, you find yourself in 2018 or so
#working for Larian Studios. Currently, they are working on the early prototypes of the hype
#upcoming game "Baldur's Gate 3". BG3 is a game that uses the Dungeons & Dragons 5th edition rules
#as its framework for gameplay. You have been given a basic dictionary of some of the main hero
#characters and some of the enemies they may face, and are tasked with making an early prototype
#of one of the party members fighting against an enemy until one of them hits zero HP (dies).
while True:
    partyDict = {
        "Laezel" : {
            "HP" : 48,
            "Init" : 1,
            "AC" : 17,
            "AtkMod": 6,
            "Damage" : random.randint(1,6) + random.randint(1,6) + 3
        },
        "Shadowheart" : {
            "HP" : 40,
            "Init" : 1,
            "AC" : 18,
            "AtkMod": 4,
            "Damage" : random.randint(1,6) + 3,
        },
        "Gale" : {
            "HP" : 32,
            "Init" : 1,
            "AC" : 14,
            "AtkMod": 6,
            "Damage" : random.randint(1,10) + random.randint(1,10),
        },
        "Astarion" : {
            "HP" : 40,
            "Init" : 3,
            "AC" : 14,
            "AtkMod": 5,
            "Damage" : random.randint(1,8) + random.randint(1,6) + 4,
        }
    }

    enemyDict = {
        "Goblin" : {
            "HP" : 7,
            "Init" : 0,
            "AC" : 12,
            "AtkMod": 4,
            "Damage" : random.randint(1,6) + 2
        },
        "Orc": {
            "HP" : 15,
            "Init": 1,
            "AC" : 13,
            "AtkMod": 5,
            "Damage" : random.randint(1,12) + 3
        },
        "Troll": {
            "HP" : 84,
            "Init": 1,
            "AC" : 15,
            "AtkMod": 7,
            "Damage" : random.randint(1,6) + random.randint(1,6) + 4
        },
        "Mindflayer": {
            "HP" : 71,
            "Init": 1,
            "AC" : 15,
            "AtkMod": 7,
            "Damage" : random.randint(1,10) + random.randint(1,10) + 4
        },
        "Dragon": {
            "HP" : 127,
            "Init": 2,
            "AC" : 18,
            "AtkMod": 7,
            "Damage" : random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4
        },
    }

    #Combat consists of these steps:

    #1. Rolling for 'initiative' to see who goes first. This is determined by rolling a
    #20-sided die (d20) and adding their initiative modifier (If the roll is the same,
    #assume the hero goes first).

    # 2. Rolling to attack. This is determined by rolling a 20-sided die (d20) and adding their
    # attack modifier. The attack hits if it matches or is higher than the target's Armor Class (AC).
    # If the d20 rolled to attack is an unmodified ("natural") 20, the attack automatically hits and
    # the character deals double damage. If the d20 rolled to attack is an unmodified ("natural") 1,
    # the attack automatically misses

    # 3. If the attack hits, roll damage and subtract it from the target's hit points.

    # 4. The second in initiative rolls to attack (and rolls damage) afterwards.

    # 5. Repeat steps 2-5 until one of the characters is dead.
    print("Who do you choose?")
    print()
    choice1 = int(input("Press 1 for Laezel, 2 for Shadowheart, 3 for Gale, 4 for Astarion: "))
    print()
    if choice1 == 1:
        print(f"You are now Laezel, HP: {partyDict['Laezel']['HP']}")
        hero = partyDict['Laezel']
    elif choice1 == 2:
            print(f"You are now Shadowheart, HP: {partyDict['Shadowheart']['HP']}")
            hero = partyDict['Shadowheart']
    elif choice1 == 3:
            print(f"You are now Gale, HP : {partyDict['Gale']['HP']}")
            hero = partyDict['Gale']
    else:
        print(f"You are now Astarion, HP: {partyDict['Astarion']['HP']}")
        hero = partyDict['Astarion']
    print()
    print("Who are you fighting?")
    print()
    choice2 = int(input("Press 1 for Goblin, 2 for Orc, 3 for Troll, 4 for Mindflayer, 5 for Dragon: "))
    print()
    if choice2 == 1:
        print(f"You are now fighting Goblin, HP: {enemyDict['Goblin']['HP']}")
        enemy = enemyDict['Goblin']
    elif choice2 == 2:
            print(f"You are now fighting Orc, HP: {enemyDict['Orc']['HP']}")
            enemy= enemyDict['Orc']
    elif choice2 == 3:
            print(f"You are now fighting Troll, HP: {enemyDict['Troll']['HP']}")
            enemy = enemyDict['Troll']
    elif choice2 == 4:
        print(f"You are now fighting Mindflayer, HP: {enemyDict['Mindflayer']['HP']}")
        enemy = enemyDict['Mindflayer']
    else:
        print(f"You are now fighting Dragon, HP: {enemyDict['Dragon']['HP']}")
        enemy = enemyDict['Dragon']
    print()
    print("\nRolling to see who attacks first...")
    hero_roll = random.randint(1,20) + hero['Init']
    time.sleep(2)
    print(f"Your roll: {hero_roll}")
    enemy_roll = random.randint(1,20) + enemy['Init']
    time.sleep(2)
    print(f"The enemies roll: {enemy_roll}")
    while hero_roll == enemy_roll:
        print()
        hero_roll = random.randint(1, 20) + hero['Init']
        time.sleep(3)
        print(f"Your roll: {hero_roll}")
        print()
        enemy_roll = random.randint(1, 20) + enemy['Init']
        time.sleep(3)
        print(f"The enemies roll: {enemy_roll}")
        print()
        time.sleep(3)
    if hero_roll>=enemy_roll:
            print("\nYou attack first!")
            player = True
            time.sleep(3)
    else:
        print("\nThe enemy attacks first!")
        player = False
        time.sleep(3)

    while hero['HP'] > 0 and enemy['HP'] > 0:
        if player == True:
            print("\nIt is your turn!")
            d20 = random.randint(1, 20)
            time.sleep(3)
            if d20 == 20:
                dmg = hero['Damage'] * 2
                enemy['HP']-=dmg
                print(f"Natural 20! Double Damage! You deal {dmg} damage. Enemy HP: {max(0, enemy['HP'])}")
                time.sleep(3)
            elif d20 == 1:
                print(f"Natural 1... Critical miss. You don't deal any damage. Enemy HP: {max(0, enemy['HP'])}")
                time.sleep(3)
            else:
                hitpoint1 = d20 + hero['AtkMod']
                if hitpoint1 >= enemy['AC']:
                    dmg = hero['Damage']
                    enemy['HP']-=dmg
                    print(f"You rolled {hitpoint1} and hit the enemy for {dmg} damage! Enemy HP: {max(0, enemy['HP'])}")
                    time.sleep(3)
                else:
                    print(f"You rolled a {hitpoint1} and missed! Enemy HP: {max(0, hero['HP'])}")
                    time.sleep(3)
            player = False
        else:
            print("\nIt is the enemy's turn!")
            d20 = random.randint(1, 20)
            if d20 == 20:
                dmg = enemy['Damage'] * 2
                hero['HP'] -= dmg
                print(f"Natural 20! Double Damage! The enemy deals {dmg} damage. Your HP: {max(0, hero['HP'])}")
                time.sleep(3)
            elif d20 == 1:
                print("Natural 1... Critical miss. He doesn't deal any damage. Your HP: {max(0, hero['HP'])}")
                time.sleep(3)
            else:
                hitpoint2 = d20 + enemy['AtkMod']
                if hitpoint2 >= hero['AC']:
                    dmg = enemy['Damage']
                    hero['HP'] -= dmg
                    print()
                    print(f"He rolled a {hitpoint2} and hit you for {dmg} damage! Your HP: {max(0, hero['HP'])}")
                    time.sleep(3)
                else:
                    print(f"He rolled a {hitpoint2} and missed! Your HP: {max(0, hero['HP'])}")
                    time.sleep(3)
            player = True

    if hero['HP'] > 0:
        print(f"\nYou won the fight with {hero['HP']} HP remaining!")
    else:
        print(f"\nThe enemy won the fight with {enemy['HP']} HP remaining... You are a loser.")
    retry = input("\nWould you like to retry? (Y/N): ").strip().upper()
    if retry != "Y":
        print("\nThanks for playing my game!")
        break