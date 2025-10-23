import tkinter as tk
from tkinter import messagebox
from game_logic import TicTacToe

class TicTacToeUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe with AI")
        self.root.resizable(False, False)

        # Game + difficulty
        self.difficulty = "Easy"
        self.game = TicTacToe(difficulty=self.difficulty)

        # Scores
        self.player_score = 0
        self.ai_score = 0
        self.draws = 0

        # UI elements
        self.buttons = [None] * 9   # flat list matching game.board indices
        self.create_menu()
        self.create_board()
        self.create_scoreboard()

    def create_menu(self):
        menu_bar = tk.Menu(self.root)
        self.root.config(menu=menu_bar)

        # Difficulty
        diff_menu = tk.Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="Difficulty", menu=diff_menu)
        for lvl in ("Easy", "Medium", "Hard", "Unbeatable"):
            diff_menu.add_command(label=lvl, command=lambda l=lvl: self.set_difficulty(l))

        menu_bar.add_command(label="Reset Scores & Board", command=self.reset_game)

    def create_board(self):
        board_frame = tk.Frame(self.root)
        board_frame.pack(padx=10, pady=10)
        for r in range(3):
            for c in range(3):
                idx = r * 3 + c
                btn = tk.Button(
                    board_frame,
                    text="",
                    font=("Arial", 20),
                    width=5,
                    height=2,
                    command=lambda i=idx: self.player_move(i)
                )
                btn.grid(row=r, column=c, padx=4, pady=4)
                self.buttons[idx] = btn

    def create_scoreboard(self):
        self.score_label = tk.Label(self.root, text=self._score_text(), font=("Arial", 14))
        self.score_label.pack(pady=(0,10))

    def _score_text(self):
        return f"Player: {self.player_score}   AI: {self.ai_score}   Draws: {self.draws}"

    def set_difficulty(self, level):
        self.difficulty = level
        # re-create game with new difficulty but keep scores
        self.game = TicTacToe(difficulty=self.difficulty)
        self.reset_board()
        messagebox.showinfo("Difficulty", f"Set to {level}")

    def player_move(self, index):
        # If cell empty and no winner yet
        if self.game.board[index] == " " and self.game.current_winner is None:
            moved = self.game.make_move(index, "X")
            if not moved:
                return
            self.update_board()

            if self.game.current_winner == "X":
                self.player_score += 1
                messagebox.showinfo("Game Over", "You win! 🎉")
                self.update_scoreboard()
                self.reset_board()
                return

            # AI's turn
            ai_index = self.game.ai_move()
            self.update_board()

            if self.game.current_winner == "O":
                self.ai_score += 1
                messagebox.showinfo("Game Over", "AI wins! 🤖")
                self.update_scoreboard()
                self.reset_board()
                return

            # check draw
            if not self.game.available_moves() and self.game.current_winner is None:
                self.draws += 1
                messagebox.showinfo("Game Over", "It's a draw!")
                self.update_scoreboard()
                self.reset_board()

    def update_board(self):
        for i in range(9):
            self.buttons[i]["text"] = self.game.board[i]
            if self.game.board[i] != " ":
                self.buttons[i]["state"] = "disabled"
            else:
                self.buttons[i]["state"] = "normal"

    def update_scoreboard(self):
        self.score_label.config(text=self._score_text())

    def reset_board(self):
        self.game.reset_game()
        for btn in self.buttons:
            btn.config(text="", state="normal")

    def reset_game(self):
        # reset scores + board
        self.player_score = 0
        self.ai_score = 0
        self.draws = 0
        self.update_scoreboard()
        self.reset_board()


if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeUI(root)
    root.mainloop()
