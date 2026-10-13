#EJERCICIO EJEMPLAR PARA LA PRUEBA DEL 15/10 (suponiendo que entre un ejercicio así)
# En un sistema automatizado tenemos robots R1, drones D2 y estaciones de energía E.
# Condición inicial sugerida para simular al menos 25 segundos sin extinción:
#     • Robots R1: 10
#     • Drones D2: 6
#     • Estaciones E: 50
R1 = 10
D2 = 6
E = 50
d = 0
# Pasan los siguientes sucesos en este orden:
while (R1 > 0 and D2 > 0) or (R1 < 0 and E < 0) or (D2 < 0 and E < 0):
    d += 1
# Cada dia:
#     Las estaciones de energía E se duplican.
    E *=2
# Cada 2 dias:
#     Cada robot R1 consume 4 estaciones E para recargarse y se duplica.
#     Si no hay suficientes estaciones, el robot se apaga (muere).
    if d%2 == 0:
        if E >= R1*4:
# esto (mi metodo) es correcto tambien
#           R1 -= 4*E - R1
    #       E -= R1*4
    #       if E < 0:
    #           E = 0
    #       R1 *= 2
            E -= R1*4
            R1 *= 2
        else:
            R1 = E//4 * 2
            E %= 4
# Cada 3 dias:
#     Cada 2 drones D2 desactivan 1 robot R1.
#     Luego, cada dron consume 3 estaciones E para potenciarse y se duplica.
#       Si no hay suficientes estaciones, se apaga.
    if d%3 == 0:
        if R1 > D2//2:
            R1 -= D2//2
        else:
            R1 = 0
        if E >= D2*3:
            E -= D2 * 3
            D2 *= 2
        else:
            D2 = E // 3 * 2
            E %= 3
# Cada 4 dias:
#     Cada 50 estaciones sobrecargan y destruyen 2 robots. (E//50 * 2 = E//25)
#     Además, cada 4 robots R1 logran hackear y destruyen 1 drone .
    if d%4 == 0:
        if R1 > E//50 * 2:
            R1 -= E //50 * 2
        else:
            R1 = 0
        if D2 > R1//4:
            D2 -= R1//4
        else:
            D2 = 0
    print(f"Día {d}: Robots: {R1} Drones: {D2} Estaciones: {E}")