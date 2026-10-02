cabecera="Datos Clientes".center(47,"*")+"\n"+\
         "{:20}{:>5}    {:10}{:>10}\n".format("Nombre","Edad","Dni","Tfn")+"*"*47+"\n"
print(cabecera)
datos=""
nombre=input("Nuevo nombre: ")
edad=input("Edad: ")
dni=input("Dni: ")
tfn=input("Teléfono: ")
linea="{:20}{:>5}   {:10}{:>10}\n".format(nombre,edad,dni,tfn)
datos+=linea
print(cabecera+datos)