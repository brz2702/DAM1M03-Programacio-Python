import random

matrix = []
dimension = 3
data = ""
for i in range(dimension):
    matrix.append([])
    for j in range(dimension):
        matrix[i].append(random.randrange(100))
        data += str(matrix[i][j]).rjust(5)
    data += "\n"

print("Unordered matrix:", data, sep = "\n")

for column in range(dimension):
    for step in range(len(matrix[0]) - 1):
        for i in range(len(matrix[0]) - 1, step, -1):
            if matrix[i][column] > matrix[i - 1][column]:
                aux = matrix[i][column]
                matrix[i][column] = matrix[i - 1][column]
                matrix[i - 1][column] = aux

data = ""
for i in range(dimension):
    for j in range(dimension):
        data += str(matrix[i][j]).rjust(5)
    data += "\n"
print("Vertically ordered matrix:", data, sep = "\n")