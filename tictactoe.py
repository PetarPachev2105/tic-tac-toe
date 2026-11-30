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
        if x not in [0, 1, 2] or y not in [0, 1, 2]:
            print("The coordinates you have entered are not valid.")
            return
        if self.board[x][y] != "_":
            print("The cell is already taken, select another one.")
            return

        self.board[x][y] = 'X' if self.count % 2 == 0 else 'O'
        if self.count >= 4:
            self.game_over()
        self.count += 1

        self.print_board()

    def print_board(self):
        print("\n \n")
        for row in self.board:
            symbols_in_row = ""
            for symbol in row:
                symbols_in_row += f"{symbol} "
            print(symbols_in_row)
        print("\n \n")

    def game_over(self):
        has_winner = self.check_rows() or self.check_columns() or self.check_diagonals()

        if has_winner:
            self.result = '1' if self.count % 2 == 0 else '2'
            self.print_board()
            return

        if self.count == 8:
            self.result = 'Draw'

    def check_rows(self):
        for row in range(3):
            if self.board[row][0] == '_':
                continue
            if self.board[row][0] == self.board[row][1] == self.board[row][2]:
                return True
        return False

    def check_columns(self):
        for col in range(3):
            if self.board[0][col] == '_':
                continue
            if self.board[0][col] == self.board[col][col] == self.board[2][col]:
                return True
        return False

    def check_diagonals(self):
        main = self.board[0][0] == self.board[1][1] == self.board[2][2]
        second = self.board[0][2] == self.board[1][1] == self.board[2][0]
        return main or second