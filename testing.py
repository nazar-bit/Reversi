import player
from find_valid_moves import find_valid_moves
from copy import deepcopy



def print_board(board):
    for row in board:
        r = ''
        for stone in row:
            if stone == -1:
                r += ' -'
            else:  r += ' ' + str(stone)
        print(r)



# def test1():
#     board_correct = [
#         [10, 90, 85, 20, 85, 20, 90, 10],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [10, 90, 20, 20, 20, 20, 90, 10],
#     ]

#     board = [
#         [-1, -1, -1, 1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#     ]

#     p = player.MyPlayer(0, 1)
#     p.change_edge_priorities(board, (0, 0), (1, 0))
#     p.change_edge_priorities(board, (0, 0), (0, 1))
#     p.change_edge_priorities(board, (7, 0), (0, 1))
#     p.change_edge_priorities(board, (0, 7), (1, 0))
#     if p.priorities_table == board_correct:
#         print(".", end ='')
#     else:
#         print("test1 failed")
#         print("Test Output")
#         print_board(p.priorities_table)
#         print("Correct Output")
#         print_board(board_correct)


# def test2():
#     board_correct = [
#         [10, 5, 20, 20, 20, 20, 90, 10],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [10, 90, 20, 20, 20, 20, 90, 10],
#     ]

#     board = [
#         [-1, -1, 1, 1, 1, 1, 0, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#     ]

#     p = player.MyPlayer(0, 1)
#     p.change_edge_priorities(board, (0, 0), (1, 0))
#     p.change_edge_priorities(board, (0, 0), (0, 1))
#     p.change_edge_priorities(board, (7, 0), (0, 1))
#     p.change_edge_priorities(board, (0, 7), (1, 0))
#     if p.priorities_table == board_correct:
#         print(".", end ='')
#     else:
#         print("test2 failed")
#         print("Test Output")
#         print_board(p.priorities_table)
#         print("Correct Output")
#         print_board(board_correct)


# def test3():
#     board_correct = [
#         [10, 90, 20, 20, 20, 5, 90, 10],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [10, 90, 20, 20, 20, 20, 90, 10],
#     ]

#     board = [
#         [-1, -1, 0, 1, 1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#     ]

#     p = player.MyPlayer(0, 1)
#     p.change_edge_priorities(board, (0, 0), (1, 0))
#     p.change_edge_priorities(board, (0, 0), (0, 1))
#     p.change_edge_priorities(board, (7, 0), (0, 1))
#     p.change_edge_priorities(board, (0, 7), (1, 0))
#     if p.priorities_table == board_correct:
#         print(".", end ='')
#     else:
#         print("test3 failed")
#         print("Test Output")
#         print_board(p.priorities_table)
#         print("Correct Output")
#         print_board(board_correct)


# def test4():
#     board_correct = [
#         [10, 90, 20, 85, 20, 20, 90, 10],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [10, 90, 20, 20, 20, 20, 90, 10],
#     ]

#     board = [
#         [-1, -1, -1, -1, 0, 1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#     ]

#     p = player.MyPlayer(0, 1)
#     p.change_edge_priorities(board, (0, 0), (1, 0))
#     p.change_edge_priorities(board, (0, 0), (0, 1))
#     p.change_edge_priorities(board, (7, 0), (0, 1))
#     p.change_edge_priorities(board, (0, 7), (1, 0))
#     if p.priorities_table == board_correct:
#         print(".", end ='')
#     else:
#         print("test4 failed")
#         print("Test Output")
#         print_board(p.priorities_table)
#         print("Correct Output")
#         print_board(board_correct)


# def test5():
#     board_correct = [
#         [10, 90, 20, 20, 20, 20, 90, 10],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 85],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 85],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [10, 90, 20, 20, 20, 20, 90, 10],
#     ]

#     board = [
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, 1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#     ]

#     p = player.MyPlayer(0, 1)
#     p.change_edge_priorities(board, (0, 0), (1, 0))
#     p.change_edge_priorities(board, (0, 0), (0, 1))
#     p.change_edge_priorities(board, (7, 0), (0, 1))
#     p.change_edge_priorities(board, (0, 7), (1, 0))
#     if p.priorities_table == board_correct:
#         print(".", end ='')
#     else:
#         print("test5 failed")
#         print("Test Output")
#         print_board(p.priorities_table)
#         print("Correct Output")
#         print_board(board_correct)


# def test6():
#     board_correct = [
#         [10, 90, 20, 85, 20, 85, 90, 10],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [10, 90, 20, 20, 20, 20, 90, 10],
#     ]

#     board = [
#         [-1, -1, 0, -1, 1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#     ]

#     p = player.MyPlayer(0, 1)
#     p.change_edge_priorities(board, (0, 0), (1, 0))
#     p.change_edge_priorities(board, (0, 0), (0, 1))
#     p.change_edge_priorities(board, (7, 0), (0, 1))
#     p.change_edge_priorities(board, (0, 7), (1, 0))
#     if p.priorities_table == board_correct:
#         print(".", end ='')
#     else:
#         print("test6 failed")
#         print("Test Output")
#         print_board(p.priorities_table)
#         print("Correct Output")
#         print_board(board_correct)


# def test7():
#     board_correct = [
#         [10, 90, 20, 20, 20, 20, 90, 10],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [10, 90, 20, 20, 85, 20, 85, 10],
#     ]

#     board = [
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, 1, -1, -1],
#     ]

#     p = player.MyPlayer(0, 1)
#     p.change_edge_priorities(board, (0, 0), (1, 0))
#     p.change_edge_priorities(board, (0, 0), (0, 1))
#     p.change_edge_priorities(board, (7, 0), (0, 1))
#     p.change_edge_priorities(board, (0, 7), (1, 0))
#     if p.priorities_table == board_correct:
#         print(".", end ='')
#     else:
#         print("test7 failed")
#         print("Test Output")
#         print_board(p.priorities_table)
#         print("Correct Output")
#         print_board(board_correct)


# def test8():
#     board_correct = [
#         [10, 90, 20, 20, 20, 20, 5, 10],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [10, 90, 20, 20, 20, 20, 90, 10],
#     ]

#     board = [
#         [-1, -1, 0, 1, 1, 1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#     ]

#     p = player.MyPlayer(0, 1)
#     p.change_edge_priorities(board, (0, 0), (1, 0))
#     p.change_edge_priorities(board, (0, 0), (0, 1))
#     p.change_edge_priorities(board, (7, 0), (0, 1))
#     p.change_edge_priorities(board, (0, 7), (1, 0))
#     if p.priorities_table == board_correct:
#         print(".", end ='')
#     else:
#         print("test8 failed")
#         print("Test Output")
#         print_board(p.priorities_table)
#         print("Correct Output")
#         print_board(board_correct)


# def test9():
#     board_correct = [
#         [10, 90, 20, 85, 20, 20, 90, 10],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [10, 90, 20, 20, 20, 20, 90, 10],
#     ]

#     board = [
#         [-1, -1, 1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#     ]

#     p = player.MyPlayer(0, 1)
#     p.change_edge_priorities(board, (0, 0), (1, 0))
#     p.change_edge_priorities(board, (0, 0), (0, 1))
#     p.change_edge_priorities(board, (7, 0), (0, 1))
#     p.change_edge_priorities(board, (0, 7), (1, 0))
#     if p.priorities_table == board_correct:
#         print(".", end ='')
#     else:
#         print("test9 failed")
#         print("Test Output")
#         print_board(p.priorities_table)
#         print("Correct Output")
#         print_board(board_correct)


# tests = (test1, test2, test3, test4, test5, test6, test7, test8, test9)
# for test in tests:
#     test()


# def test1():
#     board_correct = [
#         [10, 90, 20, 85, 20, 20, 90, 10],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [20, 70, 50, 50, 50, 50, 70, 20],
#         [90, 100, 70, 70, 70, 70, 100, 90],
#         [10, 90, 20, 20, 20, 20, 90, 10],
#     ]

#     board = [
#         [-1, -1, 1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#         [-1, -1, -1, -1, -1, -1, -1, -1],
#     ]

#     p = player.MyPlayer(0, 1)
#     p.change_edge_priorities(board, (0, 0), (1, 0))
#     p.change_edge_priorities(board, (0, 0), (0, 1))
#     p.change_edge_priorities(board, (7, 0), (0, 1))
#     p.change_edge_priorities(board, (0, 7), (1, 0))
#     if p.priorities_table == board_correct:
#         print(".", end ='')
#     else:
#         print("test9 failed")
#         print("Test Output")
#         print_board(p.priorities_table)
#         print("Correct Output")
#         print_board(board_correct)

# tests = (test1)
# for test in tests:
#     test()


board = [
        [1, 1, 1, 1, 1, 1, 1, 1],
        [1, 1, 1, 1, 1, 1, 1, 1],
        [1, 1, 1, 1, 1, 1, 1, 1],
        [1, 1, 1, 1, 1, 1, 1, 1],
        [0, 1, 1, 1, 1, 1, 1, 1],
        [1, 1, 1, 1, 1, 1, 1, 1],
        [-1, -1, 1, 1, 1, 1, 1, 1],
        [-1, -1, 1, 0, 1, 1, 1, 1],
    ]

p = player.MyPlayer(0, 1)
valid_moves = list(find_valid_moves(board, p.my_color, p.opponent_color))
print(p.calculate_minimax(valid_moves, deepcopy(board)))