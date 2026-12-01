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
        # TODO: if x and y in [0,1,2] 
        allowed_moves = [0,1,2]
        if x not in allowed_moves or y not in allowed_moves:
            print("Out of scope, try again")
            return
        
         # TODO: check if occupied 
        if not self.board[x][y] == "_":
            print("Occupied space, try again")
            return

        # TODO: if result = None 
        if self.result is not None:
            print("Game currently not in progress")
            return

        self.board[x][y] = 'X' if self.count % 2 == 0 else 'O'
        if self.count >= 4:
            self.game_over()
        self.count += 1

        self.print_board()

    def print_board(self):
        # TODO: ...
        for board_places in self.board:
            print(board_places)

    def reset_game(self):
        self.count = 0
        self.board = [
            ['_', '_', '_'],
            ['_', '_', '_'],
            ['_', '_', '_']
        ]
        self.result = None


    def game_over(self):
        has_winner = self.check_rows() or self.check_columns() or self.check_diagonals()

        if has_winner:
            self.result = 'Player 1 Wins' if self.count % 2 == 0 else 'Player 2 Wins'
            

        if self.result == 'Player 1 Wins':
            self.player1.win()
            return
            

        if self.result == 'Player 2 Wins':
            self.player2.win()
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
            if self.board[0][col] == self.board[1][col] == self.board[2][col]:
                return True
        return False

    def check_diagonals(self):
        main = self.board[0][0] == self.board[1][1] == self.board[2][2] != "_"
        second = self.board[0][2] == self.board[1][1] == self.board[2][0] != "_"
        return main or second