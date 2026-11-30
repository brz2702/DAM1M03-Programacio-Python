elves = 8000
dragons = 50
orcs = 5000
day = 0
results = ""

while elves > 0 and dragons > 0 and orcs > 0:
    #every day
    day += 1
    orcs -= dragons * 3
    if orcs < 0:
        orcs = 0
    elves -= dragons * 2
    if elves < 0:
        elves = 0

    #every 2 days
    if day % 2 == 0:
        if elves > orcs // 5:
            elves -= orcs // 5
            orcs += orcs // 5 * 2
        else:
            orcs += elves
            elves = 0

    #every 3 days
    if day % 3 == 0:
        orcs -= elves // 20
        if orcs < 0:
            orcs = 0
        dragons -= orcs // 500
        if dragons < 0:
            dragons = 0

    #every 4 days
    if day % 4 == 0:
        elves += 300

    results += "day {}: elves = {}; dragons = {}; orcs = {}\n".format(day, elves, dragons, orcs)

print(results)
