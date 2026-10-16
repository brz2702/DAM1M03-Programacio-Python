"""
1) formateig de la següent taula
Agosto      111111111
Kp          222222222
Agente      333333333
Hachiko     444444444
2) si la cadena està ordenada, inserir un nou contacte, de forma ordenada creixentment
3)si la cadena no està ordenada, ordenar-la per noms de forma creixent
"""
#cadena = nombre(separador)tfn;nombre(separador)tfn;...
cadena = "Agosto*+123 45 67 89;Kp*+234 56 78 91;Agente*+345 67 89 12;Hachiko*+456 78 91 23;"
taula = ""
l_inicial = len(cadena)
for i in range(cadena.count(";")):
    contacte = ""
    if i == 0:
        inici = 0
        final = cadena.find(";")
    else:
        inici = final + 1
        final = cadena.find(";", inici)
    contacte = cadena[inici:final]
    nom = contacte[:contacte.find("*")]
    tfn = contacte[contacte.find("*") + 1:]
    taula += "{:10}{}\n".format(nom, tfn)
print(taula)