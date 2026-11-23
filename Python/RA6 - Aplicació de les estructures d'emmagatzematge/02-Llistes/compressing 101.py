import random

matrix = []
data = "Matrix:\n\n"
dimension = 100
for row in range(dimension):
    matrix.append([])
    for column in range(dimension):
        matrix[row].append(random.randrange(0, 20, 2))
        data += str(matrix[row][column]).rjust(5)
    data += "\n"
print(data)

compressed_columns = []
for row in range(dimension):
    compressed_columns.append([])
    for column in range(0, dimension, 2):
        if len(matrix) % 2 == 1 and column == len(matrix[0]) - 1:
            compressed_columns[row].append(matrix[row][column])
        else:
            compressed_columns[row].append((matrix[row][column] + matrix[row][column + 1])//2)

data = "Compressed matrix 1\n\n"
for row in range(len(compressed_columns)):
    for column in range(len(compressed_columns[0])):
        data += str(compressed_columns[row][column]).rjust(5)
    data += "\n"
print(data)

compressed_columns_rows = []
for row in range(0, len(compressed_columns), 2):
    compressed_columns_rows.append([])
    for column in range(0, len(compressed_columns[0])):
        if len(compressed_columns_rows) % 2 == 1 and row == len(compressed_columns) - 1:
            compressed_columns_rows[row//2].append(compressed_columns[row][column] + compressed_columns[row][column])
        else:
            compressed_columns_rows[row // 2].append(
                (compressed_columns[row][column] + compressed_columns[row + 1][column]) // 2)

data = "Compressed matrix 2:\n\n"
for row in range(len(compressed_columns_rows)):
    for column in range(len(compressed_columns_rows[0])):
        data += str(compressed_columns_rows[row][column]).rjust(5)
    data += "\n"
print(data)