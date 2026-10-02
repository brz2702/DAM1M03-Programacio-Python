i = int(input("Total de clientes diferentes: "))
datos = ""
#el hecho de que sea un bucle es un añadido personal
while i>0:
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    dni = (input("DNI: "))
    tfn = (input("Tfn: "))
    print("Datos Clientes".center(52,"*"))
    print("Nombre".ljust(15)+"Edad".rjust(10)+"  DNI".ljust(15)+"Tfn".rjust(12)+"\n"+"*"*52)
    datos += nombre.ljust(15) + str(edad).rjust(10) + dni.rjust(15)+ tfn.rjust(12)+"\n"
    print(datos)
    i-=1