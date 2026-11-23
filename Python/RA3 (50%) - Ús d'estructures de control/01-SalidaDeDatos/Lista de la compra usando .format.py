i = int(input("Total de artículos diferentes: "))
datos = ""
while i>0:
    cabecera = "*"*40+"\n{:20}{:>10}{:>10}\n".format("Artículo","Cantidad","Precio")+"*"*40+"\n"
    artículo=input("Artículo: ")
    cantidad=int(input("Cantidad: "))
    precio=float(input("Precio: "))
    linea="{:20}{:>10}{:>10.2f}".format(artículo,cantidad,precio)
    print(cabecera,end="")
    datos += linea+"\n"
    print(datos)
    i-=1
print("Lista completada.")