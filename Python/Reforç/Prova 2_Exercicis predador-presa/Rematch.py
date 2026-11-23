aliens = 7000
humans = 10000
predators = 100
dies = 0
dades = "Dia {}: Aliens {}; Humans{}; Predators{};".format(dies, aliens, humans, predators)
while aliens > 0 and humans > 0 and predators > 0:
    dies += 1

    aliens -= predators * 5
    if aliens < 0:
        aliens = 0
    humans -= predators
    if humans < 0:
        humans = 0

    if dies % 2 == 0:
        if aliens // 10 < humans:
            humans -= aliens // 10
            aliens += aliens // 10
        else:
            aliens += humans
            humans = 0

    if dies % 3 == 0:
        aliens -= humans // 10
        if aliens < 0:
            aliens = 0
        predators -= aliens // 1000
        if predators < 0:
            predators = 0

    if dies % 4 == 0:
        humans += 500

    dades += "\nDia {:2}: Aliens {:6}; Humans{:6}; Predators{:5};".format(dies, aliens, humans, predators)
print(dades)

#por lo que sea me sale a la primera cuando no me invento el enunciado