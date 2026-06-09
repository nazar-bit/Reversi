from find_valid_moves import find_valid_moves
from find_valid_moves import is_in_range
from random import randint
from copy import deepcopy
from reversi_game import Game
from time import time


CORNERS = ((0, 0), (0, 7), (7, 7), (7, 0))
VECTORS = ((0, 1), (1, 0), (-1, 0), (0, 1), (1, 0), (0, -1), (0, -1), (-1, 0))


class MyPlayer:
    """Minimax with extra steps"""
    def __init__(self, my_color, opponent_color):
        self.my_color = my_color
        self.opponent_color = opponent_color
        self.priorities_table = [   #The table that defines the value of each tile on board
            [10, 90, 20, 20, 20, 20, 90, 10],   #The lower number - the bigger value
            [90, 100, 70, 70, 70, 70, 100, 90],
            [20, 70, 50, 50, 50, 50, 70, 20],
            [20, 70, 50, 50, 50, 50, 70, 20],
            [20, 70, 50, 50, 50, 50, 70, 20],
            [20, 70, 50, 50, 50, 50, 70, 20],
            [90, 100, 70, 70, 70, 70, 100, 90],
            [10, 90, 20, 20, 20, 20, 90, 10],
        ]
        self.board_occupation = 2   #Current board occupation
        self.minimax_full_on = 52       #The number of tiles that have to be occupied, so that minimax will work with depth 1000(In other words till the end of the game)
        self.minimax_casual_on = 10     #The number of tiles that have to be occupied for minimax with depth self.minimax_casual_depth to work
        self.minimax_casual_depth = 4      #Minimax's depth   


    def find_best_moves(self, valid_moves):
        """Uses priorities table to find the move with the smallest priority\n
           valid_moves - array of available moves"""
        best_moves = []
        smallest_priority = 101
    
        for move in valid_moves:
            if self.priorities_table[move[0]][move[1]] < smallest_priority:
                smallest_priority = self.priorities_table[move[0]][move[1]]
                best_moves = [move]
            elif self.priorities_table[move[0]][move[1]] == smallest_priority:
                best_moves.append(move)
        return best_moves


    def evaluate_board_mid_game(self, game):
        """Evaluates the board's value at the middle of the game\n
           For every corner we control the score goes up by 50, for every enemy's corner it goes down by 50\n
           For each edge tile adjacent to our corner (including those connected through our edge tiles), the score increases by 10. For each edge tile adjacent to the opponent's corner (including those connected through their edge tiles), the score decreases by 10.\n
           game - class Game from reversi_game.py"""
        score = 0
        if game.count_score(self.opponent_color) == 0: return 1000
        if game.count_score(self.my_color) == 0: return -1000
        #Those 2 arrays are used to control if we or enemy control the edges, more info inside check_edges_around_corner function
        edges_fully_occupied_my = [False, False, False, False] 
        edges_fully_occupied_enemy = [False, False, False, False]
        for i in range(len(CORNERS)):
            r = CORNERS[i][0] ; c = CORNERS[i][1]
            if game.board[r][c] == self.my_color:
                score += 50
                score += self.check_edges_around_corner(i, edges_fully_occupied_my, game.board, self.my_color)

            elif game.board[r][c] == self.opponent_color:
                score -= 50
                score -= self.check_edges_around_corner(i, edges_fully_occupied_enemy, game.board, self.opponent_color)
        return score


    def check_edges_around_corner(self, corner_number, edges_fully_occupied, board, color):
        """Calculates the score for controling edge tiles adjacent to corner\n
           corner_number - every corner has it's own number (0, 0):0 ; (0, 7):1 ; (7, 7):2 ; (7, 0):3\n
           edges_fully_occupied - every edge has it's own number (0, 0)-(0, 7):0 ; (0, 7)-(7, 7):1 ; (7, 7)-(7, 0):2 ; (7, 0)-(0, 0):3\n
           Example: corner 0 is adjacent to edges 0 and 3, corner 1 is adjacent to edges 0 and 1\n
           Example 2: The code has to check the corner with number N. It checks edge N and the edge N-1, if they aren already fully occupied by the color"""
        score = 0
        r = CORNERS[corner_number][0] ; c = CORNERS[corner_number][1]
        r += VECTORS[corner_number][0] ; c += VECTORS[corner_number][1]
        if edges_fully_occupied[corner_number] == False:
            while is_in_range(r, c, board):
                if board[r][c] == color:
                    score+=10
                elif r == CORNERS[corner_number][0]+6*VECTORS[corner_number][0] and c == CORNERS[corner_number][1]+6*VECTORS[corner_number][1]:
                    edges_fully_occupied[corner_number] = True
                    break
                else: break
                r += VECTORS[corner_number][0] ; c += VECTORS[corner_number][1]

        if edges_fully_occupied[corner_number-1] == False:
            coef = len(CORNERS)
            r = CORNERS[corner_number][0] ; c = CORNERS[corner_number][1]
            r += VECTORS[corner_number+coef][0] ; c += VECTORS[corner_number+coef][1]
            while is_in_range(r, c, board):
                if board[r][c] == color:
                    score+=10
                elif r == CORNERS[corner_number][0]+6*VECTORS[corner_number+coef][0] and c == CORNERS[corner_number][1]+6*VECTORS[corner_number+coef][1]:
                    edges_fully_occupied[corner_number]
                    break
                else: break
                r += VECTORS[corner_number+coef][0] ; c += VECTORS[corner_number+coef][1]
        return score


    def evaluate_board(self, game):
        """Evaluates the score at the end game. Only checks if the player wins, loses or if it's a draw\n
           Wins: score = 1000, Loses; score = -1000; Draw: score = 0
           game - class Game from reversi_game.py"""
        score = 0
        if game.count_score(self.my_color) > game.count_score(self.opponent_color): score = 1000
        elif game.count_score(self.my_color) < game.count_score(self.opponent_color): score = -1000
        return score


    def minimax(self, game, maximizing_player, cant_move, depth):
        # The termination clauses
        #-Both players can't move 
        if cant_move >= 2:
            return self.evaluate_board(game)
        #-Minimax has reached the max depth
        if depth <= 0:
            return self.evaluate_board_mid_game(game)
        #-The move is taking too much time
        if time() - self.start_time > .95:
            return None

        if maximizing_player:
            max_eval = float('-inf')
            maximizer_valid_moves = list(find_valid_moves(game.board, self.my_color, self.opponent_color))
            if len(maximizer_valid_moves) != 0:
                for move in maximizer_valid_moves:
                    changed_stones = game.update_board(move, self.my_color, self.opponent_color) #Applies the new move to the board
                    if (res := self.minimax(game, False, 0, depth-1)) is None: #If the move is taking too much time
                        return None
                    max_eval = max(max_eval, res)
                    game.undo_move(move, changed_stones, self.opponent_color) #Changes the board to it's original state
                    if max_eval >= 1000:
                        return max_eval
                return max_eval
            else:
                return self.minimax(game, False, cant_move+1, depth)      
             
        else:
            min_eval = float('inf')
            minimizer_valid_moves = list(find_valid_moves(game.board, self.opponent_color, self.my_color))
            if len(minimizer_valid_moves) != 0:
                for move in minimizer_valid_moves:
                    changed_stones = game.update_board(move, self.opponent_color, self.my_color) #Applies the new move to the board
                    if (res := self.minimax(game, True, 0, depth-1)) is None: #If the move is taking too much time
                        return None
                    min_eval = min(min_eval, res)
                    game.undo_move(move, changed_stones, self.my_color) #Changes the board to it's original state
                    if min_eval <= -1000:
                        return min_eval
                return min_eval
            else:
                return self.minimax(game, True, cant_move+1, depth)     


    def calculate_moves_value(self, valid_moves, board, depth):
        """Calculates moves values and returns the move with the biggest value or if -cannot find move fast returns None"""
        best_move = [None, float('-inf')]
        moves_score = []
        for move in valid_moves:
            game = Game(self.my_color, self.opponent_color, deepcopy(board))
            game.update_board(move, self.my_color, self.opponent_color)
            if (res := self.minimax(game, False, 0, depth)) is None: #If the move is taking too much time
                return None
            moves_score.append(res)

        for i in range(len(valid_moves)):   #Compares all moves by their values
            if moves_score[i] > best_move[1]:
                best_move[0] = list(valid_moves[i])
                best_move[1] = moves_score[i]
        return best_move[0]
    

    def find_move_using_table(self, valid_moves):
        """Finds the best move using priorities table and then randomly selects one move out of the moves of the same priorities"""
        best_moves = self.find_best_moves(valid_moves)
        if len(best_moves) != 0:
            i = randint(0, len(best_moves) -1)
            return best_moves[i]
        

    def select_move(self, board):
        """Selects the player's move"""
        self.start_time = time() #starts counting time
        self.board_occupation += 2  #for mine and opponent's move
        valid_moves = list(find_valid_moves(board, self.my_color, self.opponent_color)) #list of available moves

        if len(valid_moves) == 0: #If there arent any available moves returns None
            return None

        if self.minimax_full_on < self.board_occupation:
            #Finds best move using minimax with depth 1000
            move = self.calculate_moves_value(valid_moves, deepcopy(board), 1000)
            if move != None:   #Move == None is either -no available moves or -not enough time to find move with minimax
                return tuple(move)
            else:
                return self.find_move_using_table(valid_moves)
                
        elif self.minimax_casual_on < self.board_occupation:
            #Finds best move using minimax with depth self.minimax_casual_depth
            move = self.calculate_moves_value(valid_moves, deepcopy(board), self.minimax_casual_depth)
            if move != None: #Move == None is either -no available moves or -not enough time to find move with minimax
                return tuple(move)
            else:
                return self.find_move_using_table(valid_moves)
        else:
            return self.find_move_using_table(valid_moves)
            
       
       