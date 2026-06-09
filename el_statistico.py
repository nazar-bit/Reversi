from reversi_game import Game
import player
import player_ihor
import player_random
import greedy_player
import heuristic_player
import random_player


MOVE_OK = 0
CANNOT_MOVE = 100
PRINT_BOARD = -1 # -1 - Dont print anything
                # 0 - Print only score
                # 1 - Without Highlights
                # 2 - With Highlights
NUMBER_OF_GAMES = 5


def move(game, player):
    player_move = player.select_move(game.board)
    if player_move != None:
        game.change_board(player_move, player.my_color)
        stones_to_recolor = game.eval_new_stone(player_move, player.my_color, player.opponent_color)
        if PRINT_BOARD == 2:
            game.print_board_and_highlight(player_move, stones_to_recolor)
        if PRINT_BOARD == 1:
            game.print_board()
        if PRINT_BOARD != -1:
            print(f"Player 0 score is : {game.count_score(0)}\
                    Player 1 score is : {game.count_score(1)}")
            print(f"Move for player {player.my_color}")
        return MOVE_OK
    else: 
        if PRINT_BOARD != -1:
            print(f"Player {player.my_color} cannot move")
        return CANNOT_MOVE


#game.print_board()

P1_SCORE = 0
P2_SCORE = 0
DRAWS = 0
for iter in range(NUMBER_OF_GAMES):
    Player1 = player.MyPlayer(0, 1)
    #Player1 = heuristic_player.MyPlayer(0, 1)
    #Player2 = player_random.MyPlayer(1, 0)
    #Player2 = greedy_player.MyPlayer(1, 0)
    Player2 = player_ihor.MyPlayer(1, 0)
    game = Game(Player2, Player1)

    if iter > NUMBER_OF_GAMES/2:
        Player1 = player.MyPlayer(1, 0)
        #Player1 = heuristic_player.MyPlayer(1, 0)
        #Player2 = player_random.MyPlayer(0, 1)
        #Player2 = greedy_player.MyPlayer(1, 0)
        Player2 = player_ihor.MyPlayer(0, 1)
        game = Game(Player1, Player2)
        
    
    while True:
        fmove, smove = move(game, game.p1), move(game, game.p2)
        if fmove != MOVE_OK and smove != MOVE_OK: 
            if game.count_score(Player1.my_color) > game.count_score(Player2.my_color):
                P1_SCORE += 1
            elif game.count_score(Player1.my_color) < game.count_score(Player2.my_color): P2_SCORE += 1
            else:
                DRAWS += 1
            break

print(f"Player 1 score is : {P1_SCORE}\
        Player 2 score is : {P2_SCORE}\
        Draws is : {DRAWS}")


