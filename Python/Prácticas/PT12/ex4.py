#Una dupla s’escriu (a, b) i correspon a un par d’elements, per exemple, (1, ‘a’) és
#una dupla. Escriu una seqüencia que generi totes les duples dels números del 0 al 9 amb les
#lletres de l’alfabet.
for i in range(10):
    print(f"({i}, {chr(97 + i)})", end=" ")