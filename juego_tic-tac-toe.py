#juego tic-tac-toe con interzaz grafica, boton de pausa, boton de reiniciar, y contador de victorias para cada jugador
import tkinter as tk
from tkinter import messagebox
class TicTacToe:
    def __init__(self, master):
        self.master = master
        self.master.title("Tic Tac Toe")
        self.board = [[None for _ in range(3)] for _ in range(3)]
        self.current_player = "X"
        self.x_wins = 0
        self.o_wins = 0
        self.create_widgets()
    def create_widgets(self):
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        for i in range(3):
            for j in range(3):
                self.buttons[i][j] = tk.Button(self.master, text="", font=("Arial", 24), width=5, height=2,
                                               command=lambda i=i, j=j: self.make_move(i, j))
                self.buttons[i][j].grid(row=i, column=j)
        self.pause_button = tk.Button(self.master, text="Pause", command=self.pause_game)
        self.pause_button.grid(row=3, column=0)
        self.reset_button = tk.Button(self.master, text="Reset", command=self.reset_game)
        self.reset_button.grid(row=3, column=1)
        self.score_label = tk.Label(self.master, text=f"X Wins: {self.x_wins} | O Wins: {self.o_wins}")
        self.score_label.grid(row=3, column=2)
    def make_move(self, i, j):
        if self.board[i][j] is None:
            self.board[i][j] = self.current_player
            self.buttons[i][j].config(text=self.current_player)
            if self.check_winner():
                messagebox.showinfo("Game Over", f"{self.current_player} wins!")
                if self.current_player == "X":
                    self.x_wins += 1
                else:
                    self.o_wins += 1
                self.update_score()
                self.reset_game()
            elif all(all(cell is not None for cell in row) for row in self.board):
                messagebox.showinfo("Game Over", "It's a tie!")
                self.reset_game()
            else:
                self.current_player = "O" if self.current_player == "X" else "X"
    def check_winner(self):
        for i in range(3):
            if self.board[i][0] == self.board[i][1] == self.board[i][2] and self.board[i][0] is not None:
                return True
            if self.board[0][i] == self.board[1][i] == self.board[2][i] and self.board[0][i] is not None:
                return True
        if self.board[0][0] == self.board[1][1] == self.board[2][2] and self.board[0][0] is not None:
            return True
        if self.board[0][2] == self.board[1][1] == self.board[2][0] and self.board[0][2] is not None:
            return True
        return False
    def pause_game(self):
        self.pause_button.config(state="disabled")
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(state="disabled")
    def reset_game(self):
        self.board = [[None for _ in range(3)] for _ in range(3)]
        self.current_player = "X"
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(text="", state="normal")
        self.pause_button.config(state="normal")
    def update_score(self):
        self.score_label.config(text=f"X Wins: {self.x_wins} | O Wins: {self.o_wins}")
if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()

    