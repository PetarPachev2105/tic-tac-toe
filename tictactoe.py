from os import WCONTINUED


class TicTacToe:
    def __init__(self, player1, player2):
        self.count = 0
        self.board = [
            ['_', '_', '_'],
            ['_', '_', '_'],
            ['_', '_', '_']
        ]
        self.result = None
        self.player1 = player1
        self.player2 = player2

    def make_move(self, x, y):

        if x is None or y is None:
            print("Please enter coordinates")

        # TODO: if x and y in [0,1,2]
        if x < 0 or x > 2 or y < 0 or y > 2:
            print("Invalid move, index out of bounds")
            print("Try again: (Possible values for row,col [0,1,2])")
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

    def print_board(self):
        for row in range(3):
            print(self.board[row])
        if self.count % 2 == 0:
            print("Player X turn: ")
        else: print("Player O turn: ")

    def game_over(self):
        has_winner = self.check_rows() or self.check_columns() or self.check_diagonals()

        if has_winner:
            self.result = 'X is winner' if self.count % 2 == 0 else 'O is winner'
            return

        if self.count == 8:
            self.result = 'Draw'

    def check_rows(self):
        for row in range(3):
            if self.board[row][0] == '_':
                continue
            if self.board[row][0] == 'X' and self.board[row][1] == 'X' and self.board[row][2] == 'X':
                return True
        return False

    def check_columns(self):
        for col in range(3):
            if self.board[0][col] == '_':
                continue
            if self.board[0][col] == self.board[1][col] == self.board[2][col]:
                return True
        return False

    def check_diagonals(self):
        if self.board[1][1] == '_':
            return False
        main = self.board[0][0] == self.board[1][1] == self.board[2][2]
        second = self.board[0][2] == self.board[1][1] == self.board[2][0]
        return main or second