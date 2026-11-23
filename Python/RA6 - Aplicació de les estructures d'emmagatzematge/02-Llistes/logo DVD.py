import time
#dynamic_element[0] = character
#dynamic_element[1] = posX
#dynamic_element[2] = posY
#dynamic_element[3] = dirX
#dynamic_element[4] = dirY
dynamic_element = ["X",0,3,1,1]
matrix = []
dimension = 5

for row in range(dimension):
    matrix.append([])
    for column in range(dimension):
        matrix[row].append("·")
while True:
    data = ""
    for row in range(dimension):
        for column in range(dimension):
            if row == dynamic_element[2] and column == dynamic_element[1]:
                data += "X".rjust(5)
            else:
                data += str(matrix[row][column]).rjust(5)
        data += "\n"
    print(data)
    #switching directions if dynamic_element collides with a wall (only works if initial position is not a wall)
    if dynamic_element[1] + dynamic_element[3] > dimension - 1 or dynamic_element[1] + dynamic_element[3] < 0:
        dynamic_element[3] *= -1
    dynamic_element[1] += int(dynamic_element[3])

    if dynamic_element[2] + dynamic_element[4] > dimension - 1 or dynamic_element[2] + dynamic_element[4] < 0:
        dynamic_element[4] *= -1
    dynamic_element[2] += int(dynamic_element[4])
    time.sleep(1)