# En un organisme tenim bacteris B1, B2 i cèl·lules CA
# Pasan los siguientes sucesos en este orden:
# cada 1 segundo:
#   * las celulas CA, se duplican
# Cada 2 segundos:
#   * cada bacteria B1 se come 3 celulas CA y se dublica, en caso de no
#     tener suficientes celulas para comer, se muere.
# cada 3 segundos:
#   * cada 2 bacterias B2 matan 1 bacteria B1
#   * cada bacteria B1 se come 2 celulas CA y se duplica, en caso de no
#     tener suficientes celulas para comer, se muere.
# cada 4 segundos:
#   * cada 5 celulas CA, matan una Bacteria B1
#   * cada 3 Bacterias B1 matan una B2
# comenzamos con
# B1 = 100
# B2 = 50
# CA = 100
B1 = 100
B2 = 50
CA = 100
segons = 0
while (B1 > 0 and B2 > 0) or (B1 > 0 and CA > 0) or (B2 > 0 and CA > 0):
    segons += 1
    CA *= 2
    if segons%2 == 0:
        if B1 > 0:
            CA -= 3 * B1
        if B1 > 3*CA:
            B1 -= 3*B1 - CA
        B1 *= 2
    if segons%3 == 0:
        B1 -= B2//2
        if B1 > 0:
            CA -= 2*B1
        if B1 > 2*CA:
            B1 -= 2*B1 - CA
        B1 *= 2
    if segons%4 == 0:
        B1 -= CA//5
        B2 -= B1//3
    if B1 < 0:
        B1 = 0
    if B2 < 0:
        B2 = 0
    if CA < 0:
        CA = 0
    print(f"B1 = {B1}\nB2 = {B2}\nCA = {CA}\n")
    input("")