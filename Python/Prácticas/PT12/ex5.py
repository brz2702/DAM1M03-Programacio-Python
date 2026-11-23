#Indica en cadascun dels següents programes quins valors en les respectives entrades
#provoquen l’aparició dels diferents missatges.
"""
#a) misteri1.py
letra = input("Dame una letra minúscula: ")
if letra <= "k":
#valors de la a a la k
    print("Es de les primeres de l'alfabet")
else:
#valors de la l a la z
    print("Es de les ultimes de l'alfabet")
"""
#a) misteri2.py
primer_cuadrant = []
segon_cuadrant = []
tercer_cuadrant = []
quart_cuadrant = []
for i in range (360):
    if i  <= 90:
        primer_cuadrant.append(i)
    elif i <= 180:
        segon_cuadrant.append(i)
    elif i <= 270:
        tercer_cuadrant.append(i)
    elif i <= 360:
        quart_cuadrant.append(i)
print(primer_cuadrant)
print(segon_cuadrant)
print(tercer_cuadrant)
print(quart_cuadrant)
print("360º = 0º")