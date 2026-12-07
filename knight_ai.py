"""
Sophia Babayev, Section 10
Collect legal captures, then rank them from highest material value down.
"""


def knight_ai(board, knight_position):
    material_values = {"P": 1, "B": 3, "R": 5, "Q": 9}
    files = "abcdefgh"
    row, column = knight_position
    offsets = (
        (-2, -1),
        (-2, 1),
        (-1, -2),
        (-1, 2),
        (1, -2),
        (1, 2),
        (2, -1),
        (2, 1),
    )
    captures = []

    for row_change, column_change in offsets:
        target_row = row + row_change
        target_column = column + column_change

        if 0 <= target_row < 8 and 0 <= target_column < 8:
            piece = board[target_row][target_column]
            if piece in material_values:
                move = "N" + files[target_column] + str(8 - target_row)
                captures.append((material_values[piece], move))

    captures.sort(key=lambda capture: capture[0], reverse=True)
    return " ".join(move for _, move in captures)


if __name__ == "__main__":
    board = [list(input().strip()) for _ in range(8)]
    knight_position = tuple(int(value) for value in input().split(","))
    print(knight_ai(board, knight_position))