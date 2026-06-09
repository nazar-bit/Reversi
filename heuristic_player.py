from find_valid_moves import find_valid_moves
from find_valid_moves import is_in_range
from random import randint
from copy import deepcopy


class MyPlayer:
    """Player chooses random move"""
    def __init__(self, my_color, opponent_color):
        self.my_color = my_color
        self.opponent_color = opponent_color
        self.priorities_table = [
            [0, 90, 10, 10, 10, 10, 90, 0],
            [90, 100, 70, 70, 70, 70, 100, 90],
            [10, 70, 50, 50, 50, 50, 70, 10],
            [10, 70, 50, 50, 50, 50, 70, 10],
            [10, 70, 50, 50, 50, 50, 70, 10],
            [10, 70, 50, 50, 50, 50, 70, 10],
            [90, 100, 70, 70, 70, 70, 100, 90],
            [0, 100, 10, 10, 10, 10, 90, 0],
        ]
        self.board_occupation = 4
        self.endpiel_on = 56   #The number of tiles that had to be occupied for endspiel to begin


    def find_best_moves(self, valid_moves):
        best_moves = []
        smallest_priority = 101
        for move in valid_moves:
            if self.priorities_table[move[0]][move[1]] < smallest_priority:
                smallest_priority = self.priorities_table[move[0]][move[1]]

        for move in valid_moves:
            if self.priorities_table[move[0]][move[1]] == smallest_priority:
                best_moves.append(move)
        return best_moves
    

    def change_priorities_table(self, board):
        self.change_edges_priorities(board)


    def change_edges_priorities(self, board):
        self.change_edge_priorities(board, (0, 0), (1, 0))
        self.change_edge_priorities(board, (0, 0), (0, 1))
        self.change_edge_priorities(board, (7, 7), (0, -1))
        self.change_edge_priorities(board, (7, 7), (-1, 0))


    def change_edge_priorities(self, board, starting_pos, vector):
        r, c = starting_pos
        if board[r][c] == self.my_color and board[r+7*vector[0]][c+7*vector[1]] == self.my_color:
            self.priorities_table[starting_pos[0]+vector[0]][starting_pos[1]+vector[1]] = 10
            self.priorities_table[starting_pos[0]+6*vector[0]][starting_pos[1]+6*vector[1]] = 10
            return  
        
        stone_counter = 0
        while is_in_range(r, c, board):
            if board[r][c] == self.my_color:
                stone_counter += 1
            r += vector[0]  ;  c += vector[1]

        if(stone_counter == 4 or stone_counter > 5):
            self.priorities_table[starting_pos[0]+vector[0]][starting_pos[1]+vector[1]] = 10
            self.priorities_table[starting_pos[0]+6*vector[0]][starting_pos[1]+6*vector[1]] = 10

        if(stone_counter == 5):
            self.priorities_table[starting_pos[0]+vector[0]][starting_pos[1]+vector[1]] = 90
            self.priorities_table[starting_pos[0]+6*vector[0]][starting_pos[1]+6*vector[1]] = 90


   

    def select_move(self, board):
        self.board_occupation += 2  #for me and my enemy
        valid_moves = list(find_valid_moves(board, self.my_color, self.opponent_color))
        best_moves = self.find_best_moves(valid_moves)
        if len(best_moves) != 0:
            i = randint(0, len(best_moves) -1)
            return best_moves[i]       