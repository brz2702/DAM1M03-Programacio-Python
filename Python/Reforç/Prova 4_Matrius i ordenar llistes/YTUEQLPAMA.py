import random
M = []
matrix = ""

while True:
    dimension = input("Dimension: ")
    if dimension.isdigit():
        dimension = int(dimension)
        break

for i in range(dimension):
    M.append([])
    for j in range(dimension):
        M[i].append(random.randrange(100))
        matrix += str(M[i][j]).ljust(5)
    matrix += "\n"

print("Original matrix:", matrix, sep="\n")

dimension2 = dimension ** 2
for i in range(dimension2 - 1):
    for j in range(dimension2 - (i + 1)):
        f_ant = j // dimension
        c_ant = j % dimension
        f_sig = (j + 1) // dimension
        c_sig = (j + 1) % dimension
        if M[f_ant][c_ant] > M[f_sig][c_sig]:
            aux = M[f_ant][c_ant]
            M[f_ant][c_ant] = M[f_sig][c_sig]
            M[f_sig][c_sig] = aux

matrix = ""
for i in range(dimension):
    for j in range(dimension):
        matrix += str(M[i][j]).ljust(5)
    matrix += "\n"

print("Ordered matrix:", matrix, sep="\n")