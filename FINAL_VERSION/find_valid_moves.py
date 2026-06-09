VECTORS = ((1, 0), (-1, 0), (0, 1), (0, -1), (-1, -1), (-1, 1), (1, 1), (1, -1))

def find_moves_for_stone(board, row, column, my_color, op_color):
    """Finds the available moves for this particular stone\n
       my_color - stone's color\n
       op_color - opponent's stone color"""
    valid_moves = set() 

    for dir in VECTORS:
        counter = 0
        c = column  ;  r = row
        c += dir[0] ;  r += dir[1]

        while is_in_range(r, c, board):
            if board[r][c] == -1:
                if counter != 0:
                    valid_moves.add((r, c))
                    counter = 0
                break

            if board[r][c] == my_color:
                counter = 0
                break

            if board[r][c] == op_color:
                counter += 1

            c += dir[0]  ;  r += dir[1]
    if len(valid_moves) != 0: return valid_moves


def is_in_range(row, column, board):
    """Checks if the position is on board"""
    return column >= 0 and column < len(board[0]) and row >= 0 and row < len(board)


def find_valid_moves(board, my_color, op_color):
    """Finds all available moves for a stone"""
    valid_moves = set()
    for row, row_data in enumerate(board):
        for column, stone in enumerate(row_data):
            if stone == my_color:
                moves = find_moves_for_stone(board, row, column, my_color, op_color)
                if moves != None: valid_moves.update(moves)
    return valid_moves
