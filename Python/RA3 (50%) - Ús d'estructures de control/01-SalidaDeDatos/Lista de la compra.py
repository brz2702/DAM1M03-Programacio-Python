i = int(input("Total de artículos diferentes: "))
datos = ""
#el hecho de que sea un bucle es un añadido personal
while i>0:
    artículo = input("Artículo: ")
    cantidad = int(input("Cantidad: "))
    precio = float(input("Precio: "))
    print("Lista de la Compra".center(40,"*"))
    print("Artículos".ljust(20)+"Cantidad".rjust(10)+"Precio".rjust(10)+"\n"+"*"*40)
    datos += artículo.ljust(20) + str(cantidad).rjust(10) + str(precio).rjust(10)+"\n"
    print(datos)
    i-=1