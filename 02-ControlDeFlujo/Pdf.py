"""
#1)
n = int(input("Insereix un nombre enter: "))
if n % 2 == 0:
    print(f"{n} és parell.")
else:
    print(f"{n} és senar.")

#2)
h = float(input("Hores treballades: "))
m = float(input("Metres instal·lats: "))

print(f"El preu brut és: {h*30 + m*0.5}€.")
print(f"El preu + IVA és: {(h*30 + m*0.5)*1.21}€.")

#3)
x = float(input("Nombre 1: "))
y = float(input("Nombre 2: "))
z = float(input("Nombre 3: "))

if x < y < z:
    print("Nombres inserits en ordre ascendent.")
elif x > y > z:
    print("Nombres inserits en ordre descendent.")
else:
    print("Nombres no inserits en ordre ascendent ni descendent.")

#4)
n = int(input("Insereix un any: "))
if n%4 == 0 and n%100 != 0 or n%400 == 0:
    print(f"{n} és any de trespàs.")
else:
    print(f"{n} no és any de trespàs.")

#5)
h = float(input("Hores setmanals treballades: "))
p = float(input("Preu per hora treballada: "))

if h <= 35:
    print(f"Import final = {h*p}€")
else:
    print(f"Import final = {35*p + (h-35)*p*1.5}€")
"""
#6)
