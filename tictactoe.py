from os import WCONTINUED


class TicTacToe:
    def __init__(self, player1, player2):
        self.count = 0
        # self.board = [
        #     ['_', '_', '_'],
        #     ['_', '_', '_'],
        #     ['_', '_', '_']
        # ]
        self.board = [
            ['0', '1', '2'],
            ['3', '4', '5'],
            ['6', '7', '8']
        ]

        self.result = None
        self.player1 = player1
        self.player2 = player2

    def make_move(self, x, y):

        # TODO: if x and y in [0,1,2]
        if x < 0 or x > 2 or y < 0 or y > 2:
            print("Invalid move, number not in the grid")
            print("Try again: ")
            return

        # TODO: check if occupied
        if self.board[x][y] == "X" or self.board[x][y] == "O":
            print('Invalid move, the field has already been filled')
            print("Try again: ")
            return


        # TODO: if result = None

        self.board[x][y] = 'X' if self.count % 2 == 0 else 'O'
        if self.count >= 4:
            self.game_over()
        self.count += 1

        self.print_board()

        if self.result is None:
            if self.count % 2 == 0:
                print("\nPlayer X turn: ")
            else:
                print("\nPlayer O turn: ")


    def print_board(self):
        for row in range(3):
            print(self.board[row])


    def game_over(self):
        has_winner = self.check_rows() or self.check_columns() or self.check_diagonals()

        if has_winner:
            # self.result = 'X is winner' if self.count % 2 == 0 else 'O is winner'
            if self.count % 2 == 0:
                self.result = "Player X wins!"
                self.player1.increment_score()
            else:
                self.result = "Player O wins!"
                self.player2.increment_score()

            return

        if self.count == 8:
            self.result = 'Draw'

    def check_rows(self):
        for row in range(3):
            if self.board[row][0] != 'X' and self.board[row][0] != 'O':
                continue
            # if self.board[row][0] == '_':
            #     continue
            if self.board[row][0] == self.board[row][1] == self.board[row][2]:
                return True
        return False

    def check_columns(self):
        for col in range(3):
            if self.board[0][col] != 'X' and self.board[0][col] != 'O':
                continue
            # if self.board[0][col] == '_':
            #     continue
            if self.board[0][col] == self.board[1][col] == self.board[2][col]:
                return True
        return False

    def check_diagonals(self):
        if self.board[1][1] != 'X' and self.board[1][1] != 'O':
            return False
        # if self.board[1][1] == '_':
        #     return False
        main = self.board[0][0] == self.board[1][1] == self.board[2][2]
        second = self.board[0][2] == self.board[1][1] == self.board[2][0]
        return main or second