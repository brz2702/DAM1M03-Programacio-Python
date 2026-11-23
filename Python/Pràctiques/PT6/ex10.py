"""
Escriu un programa que mostri la següent sortida per pantalla (cada línia correspon a una
sentència bucle diferent)(imatge al pdf)
"""
for i in range(1, 11):
    print(f"{i}".ljust(10), end="")
print("")
for i in range(1, 11):
    i *= 2
    print(f"{i}".ljust(10), end="")
print("")
for i in range(1, 11):
    i = i*2 + 18
    print(f"{i}".ljust(10), end="")
print("")
for i in range(1, 7):
    i = i*4 + 6
    print(f"{i}".ljust(10), end="")
print("")
for i in range(40, -1, -5):
    print(f"{i}".ljust(10), end="")