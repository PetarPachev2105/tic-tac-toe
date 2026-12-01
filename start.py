from player import Player
from tictactoe import TicTacToe

player1 = Player("X")
player2 = Player("O")

game = TicTacToe(player1, player2)

if __name__ == "__main__":
    print("Tic Tac Toe Starting...")

    while game.result is None:
        print("Move pending...")
        x = int(input("Row: "))
        y = int(input("Column: "))

        game.make_move(x, y)

        if game.result is not None:
            print(f"Result: {game.result}")

            print(f"Current score = {game.player1.score} and {game.player2.score}")
            if game.player1.score > game.player2.score:
                difference = game.player1.score - game.player2.score
                print(f"Player 1 leads by {difference} wins")
            
            elif game.player1.score < game.player2.score:
                difference = game.player2.score - game.player1.score
                print(f"Player 2 leads by {difference} wins")
            
            else:
                print("Score is currently tied")

            check = input("Do you want to continue? (yes/no)").strip().lower()
            print(check)
            if check == "yes":
                game.reset_game()
            else:
                print("Goodbye :)")




# TODO: finish make_move
# TODO: finish print_board
# TODO: add something from you