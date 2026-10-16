cazadores = 6
lobos = 8
ovejas = 12
dias = 0
tabla = ""
while cazadores > 0 and lobos > 0 and ovejas > 0:
    dias += 1
#Cada 5 ovejas generan una nueva oveja
    ovejas += ovejas//5
    if dias%2 == 0:
        ovejas -= lobos//3
#Cada 3 lobos  se comen  1 oveja y estos 3 lobos crean un nuevo lobo.
        if 3*lobos > ovejas:
            lobos -= lobos%3
# Si algun lobo no encuentra más un grupo de 2 lobos más para cazar, muere.
        lobos += lobos//3
        lobos -= lobos % 2
#Viene un nuevo cazador al pueblo
        cazadores += 1
    if dias%3 == 0:
#Cada dos cazadores matan un lobo
        lobos -= cazadores//2
#Luego, cada 2 lobos sobrevivientes se come 1 oveja y de estos lobos nace un nuevo lobo.
# Si un lobo no encuentra otro lobo que le acompañe cazando ovejas, muere.
        ovejas -= lobos//2
        lobos += lobos//2 - lobos%2
    if dias%4 == 0:
#Cada 30 ovejas matan un lobo y cada 10 lobos matan un cazador
        lobos -= ovejas//30
        cazadores -= lobos//10
    if lobos < 0:
        lobos = 0
    tabla += "Dia = {}, Lobos = {}, Ovejas = {}, Cazadores = {}\n".format(dias, lobos, ovejas, cazadores)
print("Condiciones iniciales: 8 lobos, 12 ovejas y 7 cazadores\n" + tabla)