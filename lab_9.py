"""
Sophia Babayev, Section 10
Lab 9
"""


def create_2d_list(height, width, value):
    grid = []

    for i in range(height):
        row = []
        for j in range(width):
            row.append(value)
        grid.append(row)

    return grid


if __name__ == '__main__':
    matrix = create_2d_list(4, 4, 0)
    matrix[0][1] = 1
    matrix[2][3] = 2
    print(matrix)
   
