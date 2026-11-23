cadena = "Maria;Pedro Sebastian;Anabel;Andres;"
nova_cadena = ""
for i in range(cadena.count(";")):
    nom = ""
    if i == 0:
        inici = 0
        final = cadena.find(";")
    else:
        inici = final + 1
        final = cadena.find(";", inici)
    nom = cadena[inici:final]
    #s'insereix a nova cadena
    llargada_inicial = len(nova_cadena)
    if llargada_inicial == 0:
        nova_cadena = nom + ";"
    else:
        for j in range (nova_cadena.count(";")):
            if j == 0:
                nou_inici = 0
                nou_final = nova_cadena.find(";")
            else:
                nou_inici = nou_final + 1
                nou_final = nova_cadena.find(";", nou_inici)
            nou_nom = nova_cadena[nou_inici:nou_final]
            if nom < nou_nom:
                #s'insereix nom a nova cadena
                nova_cadena = nova_cadena[:nou_inici] + nou_nom + ";" + nova_cadena[nou_inici:]
                break
        if llargada_inicial == len(nova_cadena):
            nova_cadena += nom + ";"

print(nova_cadena)

#juraría que lo he copiado tal cual estaba en la pantalla pero por lo que sea está mal copiado (no sé en qué)