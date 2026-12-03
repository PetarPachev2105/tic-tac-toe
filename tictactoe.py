import json
from pathlib import Path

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
        # TODO: if x and y in [0,1,2]
        # TODO: if result = None

        self.board[x][y] = 'X' if self.count % 2 == 0 else 'O'
        if self.count >= 4:
            self.game_over()
        self.count += 1

        self.print_board()

    def print_board(self):
        # TODO: ...
        pass

    def game_over(self):
        has_winner = self.check_rows() or self.check_columns() or self.check_diagonals()

        if has_winner:
            self.result = '1' if self.count % 2 == 0 else '2'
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
            if self.board[0][col] == self.board[col][col] == self.board[2][col]:
                return True
        return False

    def check_diagonals(self):
        main = self.board[0][0] == self.board[1][1] == self.board[2][2]
        second = self.board[0][2] == self.board[1][1] == self.board[2][0]
        return main or second

    def save_score(self):
        current_result = {self.result: 1}
        file = Path("stats.json")
        if not file.exists():
            with open(file, "w") as f: 
                json.dump(current_result,f)
        else:            
            with open(file, "r") as f:
                current_result = json.load(f)
            current_result[self.result] = current_result.get(self.result, 0) + 1
            with open(file, "w") as f: 
                json.dump(current_result,f)
        with open(file, "r") as f:
            data = json.load(f)
        print(f"Stats: \n Player 1: {data['1']} wins \n Player 2: {data['2']} wins \n Draws: {data['Draw']}")

        