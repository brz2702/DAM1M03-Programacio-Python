import random
omega_nodules = 0
nodules_carved = 0
quest_nodules = 0
carves = 0
omega_planetes = 0
while omega_nodules < 11:
    input("Press enter to carve.")
    carves += 1
    carve = random.randint(1, 100)
    if carve <= 3:
        omega_nodules += 1
        nodules_carved += 1
        print(f"You carved an Omega Nodule! ({omega_nodules} acquired so far)")
    else:
        print("You carved useless garbage.")
    if carves % 6 == 0:
        input("Press enter to complete quest.")
        omega_planetes += 1
        quest_rewards = random.randint(4, 8)
        for i in range(quest_rewards):
            quest = random.randint(1, 100)
            if quest <= 2:
                omega_nodules += 1
                quest_nodules += 1
                print(f"You obtained an Omega Nodule as a quest reward! ({omega_nodules} acquired so far)")
            else:
                print("You obtained useless garbage as a quest reward.")
        print(f"You have slain {omega_planetes} Omega Planetes so far.")

print(f"\nCongratulations! You have farmed all of the 11 Omega nodules you need to craft all of its equipment!\nYou only needed to slay {omega_planetes} Omega Planetes (at least {omega_planetes*15//60} hours of farmig). {nodules_carved} Omega Nodules were carved and {quest_nodules} were acquired as quest rewards.")