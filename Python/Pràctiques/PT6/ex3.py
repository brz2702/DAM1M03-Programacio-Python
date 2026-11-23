"""
Volem fer un programa que ens ajudi a estudiar el creixement d’una bactèria dins d’un
ésser viu. Un biòleg ha calculat que a partir de 10000000 (10 milions), l’organisme hoste no
podrà sobreviure.
La bactèria es reprodueix per clonació, cada 3 minuts és capaç de generar una còpia d’ella
mateixa, passant de ser 1 a ser-ne 2. Cada còpia té les mateixes capacitats de rèplica que la
bactèria pare.
El programa ha de tornar per pantalla quantes hores triga la bactèria a assolir la xifra mortal.
"""
n = ""
while not n.isdigit():
    n = input("Quantitat base de bactèries: ")
    if not n.isdigit():
        print("Has d'inserir un valor numéric...")

n = int(n)
t = 0
while n <= 10000000:
    n *= 2
    t += 3

print(f"Esperança de  vida: {t//60}h i {t%60}min.")