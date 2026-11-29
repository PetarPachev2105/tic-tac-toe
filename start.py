from player import Player
from tictactoe import TicTacToe

player1 = Player("X")
player2 = Player("O")

game = TicTacToe(player1, player2)

if __name__ == "__main__":
    while True:
        print("Tic Tac Toe Starting...\n")
        for row in range(3):
            print(game.board[row])
        print("\nPlayer X turn: ")

        while game.result is None:
            try:
                print()
                move = int(input("Make move: "))
                x = move // 3
                y = move % 3
                # x = int(input("Row: "))
                # y = int(input("Column: "))
            except ValueError:
                print("Please enter a valid integer")
            else:
                game.make_move(x, y)

        print(f"\nResult: {game.result}")
        print(f"\nTotal score: Player X - Player O")
        print(f"{player1.get_score()} - {player2.get_score()}\n")
        rematch = input("Do you want to rematch? (y/n): ")
        if rematch == "y":
            game = TicTacToe(player1, player2)
            continue
        else:
            break








# TODO: finish make_move
# TODO: finish print_board
# TODO: add something from you