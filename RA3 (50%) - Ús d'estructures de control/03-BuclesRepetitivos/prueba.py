"""
while condicion:
    sentencia

salir = False
while not salir:
    numero = float(input("Adivina el número: "))
    if numero == 10:
        print("Lo has adivinado.")
        break
    print(f"{numero} no es el número.")
    respuesta = input("Continuar? (S/N):\n")
    if respuesta == "N":
        salir = True


for i in range(final):
for i in range(inicio,final,intervalo):

for i in range(4,12,2):
    if i == 6:
        print ("me da miedo el 3x2")
        continue
    print(i)
"""
for i in range(2,10):
    i += 100
    if i ==5:
        continue
    print(i)
#   la variable iteradora se reinicia al terminar cada ciclo, modificarla al final no sirve de nada
#   i += 5