from player import Player
from tictactoe import TicTacToe

player1 = Player("X")
player2 = Player("O")

game = TicTacToe(player1, player2)

if __name__ == "__main__":
    print("Tic Tac Toe Starting...")

while True:
    print("Tic Tac Toe Starting...\n")
    for row in range(3):
        print(game.board[row])
    print("\nPlayer X is turn: ")

    while game.result is None:
        try:
            print()
            move = int(input("Make move: "))
            x = move // 3
            y = move // 3
            x = input("Row: ")
            y = input("Column: ")
        except ValueError:
            print("Entr a integer number")
        else:
            game.make_move(x, y)

    print(f"Result: {game.result}")
    print(f"{player1.get_score()} - {player2.get_score()}\n")
    print(f"\nTotal score: Player X - Player O")



# TODO: finish make_move
# TODO: finish print_board
# TODO: add something from you