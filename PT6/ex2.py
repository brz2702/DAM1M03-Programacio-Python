"""
Farem un programa que llegeixi del teclat un número múltiple de 10. No acceptarem el
número fins que sigui múltiple de deu, si no ho és, el tornem a demanar. b) Un cop el tinguem,
el programa escriurà una sortida per pantalla tal i com es mostra ens els següents exemples:
per exemple,
entrada         missatge de sortida
1200            12 per 10 elevat a 2
2300000         23 per 10 elevat a 5
"""
n = ""
while not n.isdigit() or int(n)%10 != 0:
    n = input("Insereix un múltiple de 10: ")
    if not n.isdigit():
        print("Has d'inserir un valor numéric...")
    elif int(n)%10 != 0:
        print("El valor ha de ser múltiple de deu...")

n = int(n)
base = int(n)
exponent = 0

while base%10 == 0:
    exponent += 1
    base //= 10

print(f"{n} = {base}*10^{exponent}")

