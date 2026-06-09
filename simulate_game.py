from reversi_game import Game
import player
import player_random
import greedy_player
import heuristic_player


MOVE_OK = 0
CANNOT_MOVE = 100
WITH_HIGHLIGHTS = False

Player1 = player.MyPlayer(0, 1)
#Player1 = heuristic_player.MyPlayer(0, 1)
#Player2 = player_random.MyPlayer(1, 0)
Player2 = heuristic_player.MyPlayer(1, 0)
game = Game(Player1, Player2)


def move(game, player):
    player_move = player.select_move(game.board)
    if player_move != None:
        game.change_board(player_move, player.my_color)
        game.print_board_and_highlight(player_move, game.eval_new_stone(player_move, player.my_color, player.opponent_color))
        print(f"Player 0 score is : {game.count_score(0)}\
                Player 1 score is : {game.count_score(1)}")
        print(f"Move for player {player.my_color}")
        return MOVE_OK
    else: 
        print(f"Player {player.my_color} cannot move")
        return CANNOT_MOVE


game.print_board()

while True:
    fmove, smove = move(game, game.p1), move(game, game.p2)
    if fmove != MOVE_OK and smove != MOVE_OK: break


