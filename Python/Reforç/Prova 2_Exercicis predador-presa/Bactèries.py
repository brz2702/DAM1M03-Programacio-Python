# Descripción del problema: Simulación de microorganismos
#
# En un organismo habitan bacterias de tipo B1 y B2, junto con células CA.
# A medida que avanza el tiempo en segundos, ocurren los siguientes eventos:
segundos = 0
B1 = 100
B2 = 50
CA = 100
resultados = "Segundo {:2}: B1: {:3} B2: {:3} CA: {:3}\n".format(segundos, B1, B2, CA)
while B1 > 0 and B2 > 0 or B1 > 0 and CA > 0 or CA > 0 and B2 > 0:
    segundos += 1
    # Cada 1 segundo:
    #  - Las células CA se duplican.
    CA *= 2
    # Cada 2 segundos:
    #  - Cada bacteria B1 consume 3 células CA y se duplica. Las bacterias B1
    #    que no dispongan de suficientes células CA para alimentarse, mueren.
    if segundos % 2 == 0:
        #c: perfecto (la corrección la ha hecho al revés pero es literalmente lo mismo
        if CA//3 >= B1:
            CA -= 3 * B1
            if CA < 0:
                CA = 0
        else:
            B1 = CA // 3
            CA %= 3
        B1 *= 2
    # Cada 3 segundos:
    #  - Cada 2 bacterias B2 destruyen a 1 bacteria B1.
    #  - Tras esto, cada bacteria B1 consume 2 células CA y se duplica. Las
    #    bacterias B1 que no dispongan de suficientes células para comer, mueren.
    if segundos % 3 == 0:
        B1 -= B2//2
        if B1 < 0:
            B1 = 0
        if CA//2 >= B1:
            CA -= 2 * B1
            if CA < 0:
                CA = 0
        else:
            B1 = CA//2
            CA = CA % 2
        B1 *= 2
    # Cada 4 segundos (se da por hecho que no ocurren simultàneamente):
    #  - Cada 5 células CA destruyen a 1 bacteria B1.
    #  - Cada 3 bacterias B1 destruyen a 1 bacteria B2.
    if segundos % 4 == 0:
        B1 -= CA//5
        if B1 < 0:
            B1 = 0
        B2 -= B1//3
        if B2 < 0:
            B2 = 0
    resultados += ("Segundo {:2}: B1: {:3} B2: {:3} CA: {:3}\n".format(segundos, B1, B2, CA))
# El objetivo es calcular la población de B1, B2 y CA cada segundo dado un
# estado inicial y mostrar los resultados por pantalla.
# La simulación continua mientras al menos dos poblaciones (B1, B2, CA) sigan vivas.
# La simulación termina al dejar de cumplirse esta condición.
print(resultados)
# correcto