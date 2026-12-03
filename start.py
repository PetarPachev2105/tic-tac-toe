from player import Player
from tictactoe import TicTacToe

player1 = Player("X")
player2 = Player("O")

game = TicTacToe(player1, player2)

if __name__ == "__main__":
    print("Tic Tac Toe Starting...")

    while game.result is None:
        x = input("Row: ")
        y = input("Column: ")

        game.make_move(x, y)

    print(f"Result: {game.result}")
    game.save_score()

# TODO: finish make_move
# TODO: finish print_board
# TODO: add something from you