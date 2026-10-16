da1 = int(input("Dados del atacante:\nDado 1: "))
da2 = int(input("Dado 2: "))
da3 = int(input("Dado 3: "))
dd1 = int(input("Dados del defensor:\nDado 1: "))
dd2 = int(input("Dado 2: "))
pa = 0
pd = 0

if da1 < da2:
    aux=da1
    da1=da2
    da2=aux

if da1 < da3:
    aux=da1
    da1=da3
    da3=aux

if da2 < da3:
    aux=da3
    da3=da2
    da2=aux

if dd1 < dd2:
    aux=dd1
    dd1=dd2
    dd2=aux

if da1 > dd1:
    pa += 1
else:
    pd += 1

if da2 > dd2:
    pa += 1
else:
    pd += 1

cabecera = "*"*50 + "\n{:10}{:>10}{:>10}{:>10}{:>10}\n".format("Jugador","Dado1","Dado2","Dado3","Puntos") + "*"*50
lista = "\n{:10}{:>10}{:>10}{:>10}{:>10}".format("Atacante",da1, da2, da3, pa) + "\n{:10}{:>10}{:>10}{:>20}".format("Defensor",dd1, dd2, pd)
print(cabecera + lista)