#Escriu un programa que demani un número i escrigui els seus divisors:
n = ""
while not n.isdigit():
    n = input("Dónam un número: ")
    if not n.isdigit():
        print("Has de respondre amb un nombre enter.")
n = int(n)
print(f"Els divisors de {n} són: ", end="")
for i in range (1, n + 1):
    if n % i == 0:
        print(i, end=" ")