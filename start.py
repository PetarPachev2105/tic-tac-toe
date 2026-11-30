from player import Player
from tictactoe import TicTacToe

player1 = Player("X")
player2 = Player("O")

game = TicTacToe(player1, player2)

if __name__ == "__main__":
    print("Tic Tac Toe Starting...")

    while game.result is None:
        x = int(input("Row: "))
        y = int(input("Column: "))

        game.make_move(x, y)

    print("Player 1 wins" if game.result == "1" else "Player 2 wins")


# TODO: add something from you