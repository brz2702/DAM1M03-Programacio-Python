#matriz no necesariamente cuadrada ha de ser impresa por una función
import random
rows = random.randrange(1, 10)
columns = random.randrange(1, 10)
matrix = []

def create_matrix(matrix, rows, columns):
    for i in range(rows):
        matrix.append([])
        for j in range(columns):
            matrix[i].append(random.randrange(100))
    return matrix

def format_matrix(matrix):
    data = ""
    for row in range(len(matrix)):
        for column in range(len(matrix[0])):
            data += str(matrix[row][column]).ljust(5)
        data += "\n"
    print(data)

format_matrix(create_matrix(matrix, rows, columns))