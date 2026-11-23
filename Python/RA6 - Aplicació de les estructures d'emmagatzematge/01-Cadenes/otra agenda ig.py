datos = ""
contacto = "Pedro*Balmes 27*111111111#222222222#333333333#"
primer_separador = contacto.find("*")
segundo_separador = contacto.find("*", primer_separador + 1)
nombre = contacto[:primer_separador]
direccion = contacto[primer_separador+1:segundo_separador]
tfns = contacto[segundo_separador+1:]

for i in range(tfns.count("#")):
    if i == 0:
        inicio_tfn = 0
        final_tfn = tfns.find("#")
        tfn = tfns[inicio_tfn:final_tfn]
        datos += "{:20}{:20}{:>15}\n".format(nombre,direccion,tfn)
    else:
        inicio_tfn = final_tfn + 1
        final_tfn = tfns.find("#",inicio_tfn)
        tfn = tfns[inicio_tfn:final_tfn]
        datos += "{:20}{:20}{:>15}\n".format("","",tfn)
print(datos)