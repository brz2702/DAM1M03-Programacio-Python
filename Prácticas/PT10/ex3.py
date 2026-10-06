#3.- Escriu un programa que generi els numeros parells fins a n inclusivament.
n = ""
while not n.isdigit():
    n = input("Insereix un nombre enter: ")
    if not n.isdigit():
        print("Has d'inserir un nombre enter...")
print(f"Aquí tens la llista de tots els nombres naturals parells pertanyents al conjunt [0, {n}]:")
for i in range(0, int(n)+1, 2):
    print(i)