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
    datos += ("{0}".ljust(15) + str("{1}").rjust(10) + "{2}".rjust(15)+ "{3}".rjust(12)+"\n").format(nombre, edad, dni, tfn)
    print(datos)
    i-=1