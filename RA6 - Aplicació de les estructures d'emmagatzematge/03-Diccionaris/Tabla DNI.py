letrasDni = ('T','R','W','A','G','M','Y','F','P','D','X','B','N','J','Z','S','Q','V','H','L','C','K','E')
usuario1 = {"nombre":"Pedro Javier Morales",  "direccion": "Flores 36 8º 2º", "tfn":["+0034345345345"],"compras":[1234,423,23]}
usuario2 = {"nombre":"Maite Lopez Miravet", "direccion":"Balmes 31 1º 2º","tfn":["+0034234234235","+0034239999235"],"compras":[12344]}
usuario3 = {"nombre":"Marta Garcia Suarez",  "direccion":"Valencia 21 3º 1º","tfn": ["+0075766576575"],"compras":[34,423,23,6]}
usuarios = {"47474747X":usuario1,"24536425T":usuario2,"76767676H":usuario3}

datos = "*" * 90 + "\n" + ("{:10}{:25}{:25}{:17}{:>13}").format("Dni", "Nombre", "Direccion","Tfn", "Total Compras") + "\n" + "*" * 90 + "\n\n"

for i in usuarios:
    total_compras = 0
    tfn = ""

    for j in range(len(usuarios[i]["compras"])):
        total_compras += usuarios[i]["compras"][j]

    for j in range(len(usuarios[i]["tfn"])):
        tfn = usuarios[i]["tfn"][j]
        if j == 0:
            datos += ("{:10}{:25}{:25}{:17}{:>13}").format(i, usuarios[i]["nombre"], usuarios[i]["direccion"], tfn, total_compras) + "\n"
        else:
            datos += "{:60}{}".format("", usuarios[i]["tfn"][j]) + "\n"

    datos += "-" * 90 + "\n"

print(datos)