from find_valid_moves import find_valid_moves
from random import randint


class MyPlayer:
    """Player chooses random move"""
    def __init__(self, my_color, opponent_color):
        self.my_color = my_color
        self.opponent_color = opponent_color


    def select_move(self, board):
        valid_moves = list(find_valid_moves(board, self.my_color, self.opponent_color))
        if len(valid_moves) != 0:
            i = randint(0, len(valid_moves) -1)
            return valid_moves[i]