#E) Problema: Determinar quin és el major de tres números introduïts per teclat.
"""
x = float(input("Primer numero: "))
y = float(input("Segundo numero: "))
if x>y:
    max = x
else:
    max = y
z = float(input("Tercer numero: "))
if z>max:
    max = z
print(f"Máximo de los tres: {max}")
"""
#Alternativo: Hacer un programa similar ara una cuantidad cualquiera de números.
i = int(input("¿Cuántos números serán comparados?: "))
i0 = i
while i > 0:
    n = int(input("Ingrese numero: "))
    if i0 == i or n > max:
        max = n
    i -= 1
print(f"Máximo de los tres: {max}")