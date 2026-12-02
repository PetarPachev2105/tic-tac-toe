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
        # TODO: check if occupied
        if self.board[x][y] == "X" or self.board[x][y] == "O":
            print("Wrong move")
            print("Try again")
            return


        # TODO: if x and y in [0,1,2]
        if not (0 <= x <= 2 and 0 <= y <= 2):
            print("Failed move")
            print("Try again")
            return

        # TODO: if result = None
        if self.result is None:
            if self.count % 2 == 0:
                print("\nPlayer 1 is turn: ")
            else:
                print("\nPlayer 2 is turn: ")

        self.board[x][y] = 'X' if self.count % 2 == 0 else 'O'
        if self.count >= 4:
            self.game_over()
        self.count += 1

        self.print_board()

    def print_board(self):
        # TODO: ...
        pass
        for row in range(3):
            print(self.board[row])

    def game_over(self):
        has_winner = self.check_rows() or self.check_columns() or self.check_diagonals()

        if has_winner:
            self.result = '1' if self.count % 2 == 0 else '2'
            if self.count % 2 == 0:
                self.result = "Player X wins!"
                self.player1.increment_score()
            else:
                self.result = "Player O wins"
                self.player2.increment_score()
            return

        if self.count == 8:
            self.result = 'Draw'

    def check_rows(self):
        for row in range(3):
            if self.board[row][0] != 'X' and self.board[row][0] != "O":
                continue
            if self.board[row][0] == 'X' and self.board[row][1] == 'X' and self.board[row][2] == 'X':
                return True
        return False

    def check_columns(self):
        for col in range(3):
            if self.board[0][col] != 'X' and self.board[0][col] != '0':
                continue
            if self.board[0][col] == self.board[col][col] == self.board[2][col]:
                return True
        return False

    def check_diagonals(self):
        if self.board[1][1] != 'X' and self.board[1][1] != '0':
            return False
        main = self.board[0][0] == self.board[1][1] == self.board[2][2]
        second = self.board[0][2] == self.board[1][1] == self.board[2][0]
        return main or second