COLOR_CHANGED_1 = "0;32"
COLOR_NEW_STONE_1 = "42"
COLOR_1 = "1;30"
COLOR_CHANGED_0 = COLOR_CHANGED_1
COLOR_NEW_STONE_0 = COLOR_NEW_STONE_1
COLOR_0 = "0;37"

class Game:
    def __init__(self, player1, player2, board = None):
        self.p1 = player1
        self.p2 = player2
        self.p1_score = 2
        self.p2_score = 2
        if board == None:
            board = [
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, 0, 1, -1, -1, -1],
            [-1, -1, -1, 1, 0, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1], 
        ]
        self.board = board

    def print_board(self):
        for row in self.board:
            r = ''
            for stone in row:
                if stone == -1:
                    r += ' -'
                else:  r += ' ' + str(stone)
            print(r)

    
    def print_board_and_highlight(self, pos, stones_to_recolor):
        for i_r, row in enumerate(self.board):
            for i_c, stone in enumerate(row):
                if stone == -1:
                    print('-', end = ' ')
                if stone == 1:
                    if pos[0] == i_r and pos[1] == i_c:
                        print(f'\033[{COLOR_NEW_STONE_1}m' + str(stone) + "\033[0m", end = ' ')
                    elif (i_r, i_c) in stones_to_recolor:
                        print(f'\033[{COLOR_CHANGED_1}m' + str(stone) + "\033[0m", end = ' ')
                    else:  
                        print(f'\033[{COLOR_1}m' + str(stone) + "\033[0m", end = ' ')
                if stone == 0:
                    if pos[0] == i_r and pos[1] == i_c:
                        print(f'\033[{COLOR_NEW_STONE_0}m' + str(stone) + "\033[0m", end = ' ')
                    elif (i_r, i_c) in stones_to_recolor:
                        print(f'\033[{COLOR_CHANGED_0}m' + str(stone) + "\033[0m", end = ' ')
                    else:  
                        print(f'\033[{COLOR_0}m' + str(stone) + "\033[0m", end = ' ')
            print()


    def change_board(self, pos, stone):
        self.board[pos[0]][pos[1]] = stone


    def count_score(self, color):
        counter = 0
        for row in self.board:
            for stone in row:
                if stone == color:
                    counter += 1
        return counter
    

    def undo_move(self, move, changed_stones, original_color):
        self.board[move[0]][move[1]] = -1
        if len(changed_stones) != 0:
            for stone in changed_stones:
                self.board[stone[0]][stone[1]] = original_color
        

    def eval_new_stone(self, pos, new_stone, op_stone):
        vectors = ((1, 0), (-1, 0), (0, 1), (0, -1), (-1, -1), (-1, 1), (1, 1), (1, -1))
        stones_to_recolor = set()

        for dir in vectors:
            stones_to_change = []
            c = pos[1]  ;  r = pos[0]
            c += dir[1] ;  r += dir[0]

            while c >= 0 and c < len(self.board[0]) and r >= 0 and r < len(self.board):
                if self.board[r][c] == -1:
                    stones_to_change = []
                    break

                elif self.board[r][c] == op_stone:
                    stones_to_change.append((r, c))

                elif self.board[r][c] == new_stone:
                    if len(stones_to_change) != 0:
                        for stone_pos in stones_to_change:
                            self.change_board(stone_pos, new_stone)
                            stones_to_recolor.add(stone_pos)
                    break

                c += dir[1]  ;  r += dir[0]
        return stones_to_recolor


    def update_board(self, pos, new_stone, op_stone):
        self.change_board(pos, new_stone)
        return self.eval_new_stone(pos, new_stone, op_stone)
        


        
        
        

