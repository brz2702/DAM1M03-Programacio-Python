#Programa que descompone cualquier número en numeros primos
x = ""
while not x.isdigit():
    x = input("Ingrese un numero: ")
    if not x.isdigit():
        print("Has de ingresar un número entero.")
x = int(x)
i = 2
exponente = 0
resul = f"{x} ="
tado = ""
usar_base = True
while x > 1:
    while x%i != 0:
        if usar_base:
            if exponente > 0:
                tado += f" {i}^{exponente} ·"
                usar_base = False
        i += 1
        exponente = 0
    x //= i
    exponente += 1
    usar_base = True
#La factorización sale bien, pero mostrar por pantalla los resultados no está ni cerca de estar bien hecho
tado += f" {i}^{exponente}"
print(resul + tado)