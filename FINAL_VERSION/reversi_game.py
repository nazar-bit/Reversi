class Game:
    def __init__(self, player1, player2, board = None):
        self.p1 = player1
        self.p2 = player2
        if board == None: #If board wasn't assigned, assigns starting board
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
        """Undoes the previous move"""
        self.board[move[0]][move[1]] = -1
        if len(changed_stones) != 0:
            for stone in changed_stones:
                self.board[stone[0]][stone[1]] = original_color
        

    def eval_new_stone(self, pos, new_stone, op_stone):
        """Evaluates new stone in a way of flipping all opponent's stones the said new stone has to flip according to the rules\n
           Returns the array of stones that have been flipped (useful for undoing the move)"""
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
        


        
        
        

