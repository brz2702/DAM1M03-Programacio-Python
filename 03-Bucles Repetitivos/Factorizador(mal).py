#Programa que descompone cualquier número en numeros primos
x = ""
while not x.isdigit():
    x = input("Ingrese un numero: ")
    if not x.isdigit():
        print("Has de ingresar un número entero.")
x = int(x)
i = 2
exponente = 0
resultado = f"{x} = 1 "
while x > 1:
    while x%i != 0:
        i += 1
        if x%(i+1) == 0:
            resultado += f"· {x}^{exponente}"
            exponente = 0
    x /= i
    exponente += 1
#La factorización sale bien, pero mostrar por pantalla los resultados no está ni cerca de estar bien hecho
print(resultado)
print(x)