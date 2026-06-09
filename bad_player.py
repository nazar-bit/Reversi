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
            [10, 90, 20, 20, 20, 20, 90, 10],
            [90, 100, 70, 70, 70, 70, 100, 90],
            [20, 70, 50, 50, 50, 50, 70, 20],
            [20, 70, 50, 50, 50, 50, 70, 20],
            [20, 70, 50, 50, 50, 50, 70, 20],
            [20, 70, 50, 50, 50, 50, 70, 20],
            [90, 100, 70, 70, 70, 70, 100, 90],
            [10, 90, 20, 20, 20, 20, 90, 10],
        ]
        self.board_occupation = 4
        self.endspiel_on = 62   #The number of tiles that have to be occupied for endspiel to begin


    def find_best_moves(self, valid_moves):
        best_moves = []
        smallest_priority = 101
        for move in valid_moves:
            if self.priorities_table[move[0]][move[1]] < smallest_priority:
                smallest_priority = self.priorities_table[move[0]][move[1]]

        for move in valid_moves:
            if self.priorities_table[move[0]][move[1]] <= smallest_priority:
                best_moves.append(move)
        return best_moves
    

    def change_priorities_table(self, board):
        self.change_edges_priorities(board)


    def change_edges_priorities(self, board):
        self.change_edge_priorities(board, (0, 0), (1, 0))
        self.change_edge_priorities(board, (0, 0), (0, 1))
        self.change_edge_priorities(board, (7, 0), (0, 1))
        self.change_edge_priorities(board, (0, 7), (1, 0))


    def change_edge_priorities(self, board, starting_pos, vector):
        r, c = deepcopy(starting_pos)
        if board[r][c] == self.my_color and board[r+7*vector[0]][c+7*vector[1]] == self.my_color:
            self.priorities_table[starting_pos[0]+vector[0]][starting_pos[1]+vector[1]] = 10
            self.priorities_table[starting_pos[0]+6*vector[0]][starting_pos[1]+6*vector[1]] = 10
            return
        
        stone_before_enemy_pos = None
        while is_in_range(r, c, board):
            if stone_before_enemy_pos != None:
                if board[r][c] != self.opponent_color:
                    if stone_before_enemy_pos == [-100, -100]:  #Not on board
                        if starting_pos[0]+6*vector[0] == r and starting_pos[1]+6*vector[1] == c:
                            self.priorities_table[r][c] = 95
                        elif starting_pos[0]+7*vector[0] == r and starting_pos[1]+7*vector[1] == c:
                            self.priorities_table[r][c] = 10
                        else:
                            self.priorities_table[r][c] = 85

                    elif board[stone_before_enemy_pos[0]][stone_before_enemy_pos[1]] == self.my_color: #My stone
                        if starting_pos[0]+7*vector[0] == r and starting_pos[1]+7*vector[1] == c:
                            self.priorities_table[r][c] = 10
                        elif starting_pos[0]+6*vector[0] == r and starting_pos[1]+6*vector[1] == c:
                            if stone_before_enemy_pos == starting_pos or stone_before_enemy_pos == [starting_pos[0] + vector[0], starting_pos[1] + vector[1]] or \
                                                                         stone_before_enemy_pos == [starting_pos[0] + 2*vector[0], starting_pos[1] + 2*vector[1]]:
                                self.priorities_table[r][c] = 5
                            else:
                                self.priorities_table[r][c] = 90
                                if is_in_range(stone_before_enemy_pos[0]-vector[0], stone_before_enemy_pos[1]-vector[1], board):
                                    self.priorities_table[stone_before_enemy_pos[0]-vector[0]][stone_before_enemy_pos[1]-vector[1]] = 85    #Stone before before enemy stone
                        else:
                            self.priorities_table[r][c] = 5

                    elif board[stone_before_enemy_pos[0]][stone_before_enemy_pos[1]] == -1: #Empty tile
                        if stone_before_enemy_pos == starting_pos:
                            self.priorities_table[starting_pos[0]][starting_pos[1]] = 5
                        elif stone_before_enemy_pos == [starting_pos[0] + vector[0], starting_pos[1] + vector[1]]:
                            if board[r][c] == self.my_color and ((starting_pos[0]+5*vector[0] == r and starting_pos[1]+5*vector[1] == c) or \
                                                                 (starting_pos[0]+6*vector[0] == r and starting_pos[1]+6*vector[1] == c) or \
                                                                 (starting_pos[0]+7*vector[0] == r and starting_pos[1]+7*vector[1] == c)):
                                self.priorities_table[stone_before_enemy_pos[0]][stone_before_enemy_pos[1]] = 5
                            else:
                                self.priorities_table[starting_pos[0]+vector[0]][starting_pos[1]+vector[1]] = 90
                                self.priorities_table[r][c] = 85
                        else:
                            if board[r][c] == self.my_color:
                                self.priorities_table[stone_before_enemy_pos[0]][stone_before_enemy_pos[1]] = 5
                            else:
                                self.priorities_table[stone_before_enemy_pos[0]][stone_before_enemy_pos[1]] = 85
                                self.priorities_table[r][c] = 85

                    stone_before_enemy_pos = None
                
            if board[r][c] == self.opponent_color:
                if stone_before_enemy_pos == None:
                    if is_in_range(r-vector[0], c-vector[1], board):
                        stone_before_enemy_pos = [r-vector[0], c-vector[1]]
                    else: stone_before_enemy_pos = [-100, -100]

            r += vector[0]  ;  c += vector[1]


    def find_best_endspiel_move(self, valid_moves, board):
        best_move = None
        best_overall_move_gain = -1000
        for move in valid_moves:
            my_gain = self.calculate_move_gain(move, self.my_color, self.opponent_color, board)
            updated_board = deepcopy(board)
            updated_board[move[0]][move[1]] = self.my_color
            enemy_gain = self.calculate_enemy_gain(updated_board)
            overall_move_gain = my_gain - enemy_gain
            if overall_move_gain > best_overall_move_gain:
                best_overall_move_gain = overall_move_gain
                best_move = move

        return best_move
    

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
    

    def calculate_enemy_gain(self, board):
        valid_moves = list(find_valid_moves(board, self.opponent_color, self.my_color))
        best_gain = 0
        for move in valid_moves:
            gain = self.calculate_move_gain(move, self.opponent_color, self.my_color, board)
            if gain > best_gain:
                best_gain = gain
        return best_gain


    def select_move(self, board):
        self.board_occupation += 2  #for me and my enemy
        valid_moves = list(find_valid_moves(board, self.my_color, self.opponent_color))
        if self.endspiel_on > self.board_occupation:
            self.change_priorities_table(board)
            best_moves = self.find_best_moves(valid_moves)
            if len(best_moves) != 0:
                i = randint(0, len(best_moves) -1)
                return best_moves[i]
        else:
            move = self.find_best_endspiel_move(valid_moves, board)
            if move != None:
                return move
         
       
       