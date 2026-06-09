from find_valid_moves import find_valid_moves
from find_valid_moves import is_in_range
from random import randint



class MyPlayer:
    """Player chooses random move"""
    def __init__(self, my_color, opponent_color):
        self.my_color = my_color
        self.opponent_color = opponent_color


    def find_greediest_move(self, valid_moves, board):
        current_gain = -1
        greediest_move = None
        for move in valid_moves:
            move_gain = self.calculate_move_gain(move, self.my_color, self.opponent_color, board)
            #print(move_gain)
            if move_gain > current_gain:
                greediest_move = move
                current_gain = move_gain
        return greediest_move


    def calculate_move_gain(self, move, stone_color, op_stone_color, board):
        vectors = ((1, 0), (-1, 0), (0, 1), (0, -1), (-1, -1), (-1, 1), (1, 1), (1, -1))
        total_gain = 0 

        for dir in vectors:
            counter = 0
            c = move[1]  ;  r = move[0]
            c += dir[0] ;  r += dir[1]

            while is_in_range(r, c, board):
                if board[r][c] == -1:
                    counter = 0
                    break

                if board[r][c] == stone_color:
                    total_gain += counter
                    counter = 0
                    break

                if board[r][c] == op_stone_color:
                    counter += 1

                c += dir[0]  ;  r += dir[1]
        return total_gain


    def select_move(self, board):
        valid_moves = list(find_valid_moves(board, self.my_color, self.opponent_color))
        if len(valid_moves) != 0:
            move = self.find_greediest_move(valid_moves, board)
            return move
        