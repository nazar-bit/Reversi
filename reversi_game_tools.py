def eval_new_stone(board, pos, new_stone, op_stone):
    vectors = ((1, 0), (-1, 0), (0, 1), (0, -1), (-1, -1), (-1, 1), (1, 1), (1, -1))
    stones_to_recolor = set()

    for dir in vectors:
        stones_to_change = []
        c = pos[1]  ;  r = pos[0]
        c += dir[1] ;  r += dir[0]

        while c >= 0 and c < len(board[0]) and r >= 0 and r < len(board):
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