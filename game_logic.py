import random
import math

WIN_COMBINATIONS = [
    (0,1,2), (3,4,5), (6,7,8),
    (0,3,6), (1,4,7), (2,5,8),
    (0,4,8), (2,4,6)
]

class TicTacToe:
    def __init__(self, difficulty="Easy"):
        self.board = [" "] * 9            # flat board indices 0..8
        self.current_winner = None       # "X", "O", or None
        self.difficulty = difficulty

    def reset_game(self):
        self.board = [" "] * 9
        self.current_winner = None

    def available_moves(self):
        return [i for i, s in enumerate(self.board) if s == " "]

    def is_full(self):
        return " " not in self.board

    def make_move(self, index, letter):
        #Place letter ('X' or 'O') at index (0..8). Return True if successful.
        if index < 0 or index > 8:
            return False
        if self.board[index] == " ":
            self.board[index] = letter
            if self.check_winner(index, letter):
                self.current_winner = letter
            return True
        return False

    def check_winner(self, index, letter):
        #Check whether placing `letter` at `index` creates a win.
        # Row check
        row_ind = index // 3
        row = [self.board[row_ind*3 + i] for i in range(3)]
        if all([s == letter for s in row]):
            return True

        # Column check
        col_ind = index % 3
        column = [self.board[col_ind + i*3] for i in range(3)]
        if all([s == letter for s in column]):
            return True

        # Diagonals (only if index is even)
        if index % 2 == 0:
            diag1 = [self.board[i] for i in (0,4,8)]
            if all([s == letter for s in diag1]):
                return True
            diag2 = [self.board[i] for i in (2,4,6)]
            if all([s == letter for s in diag2]):
                return True

        return False

    # ------- AI / difficulty --------
    def ai_move(self):
        #Choose and make a move for the AI ('O') according to difficulty.
        #Returns chosen index or None if no moves.
        if not self.available_moves():
            return None

        if self.difficulty == "Easy":
            choice = random.choice(self.available_moves())

        elif self.difficulty == "Medium":
            # try win/block, else random
            choice = self._try_win_or_block("O")
            if choice is None:
                choice = random.choice(self.available_moves())

        elif self.difficulty == "Hard":
            # mostly smart, sometimes random
            if random.random() < 0.8:
                # use shallow minimax (depth 2)
                choice = self._minimax_best_move(depth_limit=2)
            else:
                choice = random.choice(self.available_moves())

        else:  # "Unbeatable"
            choice = self._minimax_best_move(depth_limit=None)

        # place the move
        self.make_move(choice, "O")
        return choice

    def _try_win_or_block(self, symbol):
        #Return index to win (symbol) or block opponent, else None.
        opponent = "X" if symbol == "O" else "O"
        # Try to win
        for i in self.available_moves():
            self.board[i] = symbol
            if self._board_winner() == symbol:
                self.board[i] = " "
                return i
            self.board[i] = " "
        # Try to block opponent
        for i in self.available_moves():
            self.board[i] = opponent
            if self._board_winner() == opponent:
                self.board[i] = " "
                return i
            self.board[i] = " "
        return None

    def _board_winner(self):
        #Return 'X' or 'O' if someone has a winning combo on current board; else None.
        for a,b,c in WIN_COMBINATIONS:
            if self.board[a] == self.board[b] == self.board[c] != " ":
                return self.board[a]
        return None

    def _minimax_best_move(self, depth_limit=None):
        best_score = -math.inf
        best_move = None
        for i in self.available_moves():
            self.board[i] = "O"
            score = self._minimax(is_maximizing=False, depth=0, depth_limit=depth_limit)
            self.board[i] = " "
            if score > best_score:
                best_score = score
                best_move = i
        # fallback
        if best_move is None:
            return random.choice(self.available_moves())
        return best_move

    def _minimax(self, is_maximizing, depth, depth_limit):
        winner = self._board_winner()
        if winner == "O":
            return 10 - depth
        elif winner == "X":
            return depth - 10
        elif not self.available_moves():
            return 0

        if depth_limit is not None and depth >= depth_limit:
            # shallow evaluation: 0 = neutral
            return 0

        if is_maximizing:
            best = -math.inf
            for i in self.available_moves():
                self.board[i] = "O"
                score = self._minimax(False, depth+1, depth_limit)
                self.board[i] = " "
                best = max(best, score)
            return best
        else:
            best = math.inf
            for i in self.available_moves():
                self.board[i] = "X"
                score = self._minimax(True, depth+1, depth_limit)
                self.board[i] = " "
                best = min(best, score)
            return best
