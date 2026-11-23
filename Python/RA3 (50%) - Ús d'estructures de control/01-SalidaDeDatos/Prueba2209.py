cabecera = "Magatzem Logistic".center(48,"*") + "\n{:20}{:>12}{:>8}{:>8}\n".format("Producte", "Quantitat", "Preu", "Total") + "*"*48
lista = cabecera

producto = input("Primer Producte: ")
cantidad = int(input("Quantitat: "))
precio = float(input("Preu: "))
total = cantidad*precio
lista += "\n{:20}{:>12}{:>8.2f}{:>8.2f}\n".format(producto, cantidad, precio, total)
absolut = total

producto = input("Segon Producte: ")
cantidad = int(input("Quantitat: "))
precio = float(input("Preu: "))
total = cantidad*precio
lista += "\n{:20}{:>12}{:>8.2f}{:>8.2f}\n".format(producto, cantidad, precio, total)
absolut += total

producto = input("Tercer Producte: ")
cantidad = int(input("Quantitat: "))
precio = float(input("Preu: "))
total = cantidad*precio
lista += "\n{:20}{:>12}{:>8.2f}{:>8.2f}\n".format(producto, cantidad, precio, total)
absolut += total

#sobra un \n al final de cada "lista +="

lista += "*"*48 + "\n" + "Total Inventari".rjust(48) + "\n" + "{:>48.2f}".format(absolut)
print(lista)