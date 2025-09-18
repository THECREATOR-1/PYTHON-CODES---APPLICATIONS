#!/usr/bin/env python3
import tkinter as tk
from tkinter import messagebox, font
import random

class TicTacToe(tk.Tk):
    def __init__(self):
        super().__init__()
        
        # Configure the window
        self.title("Tic-Tac-Toe")
        self.geometry("400x500")
        self.configure(bg="#f0f0f0")
        self.resizable(False, False)
        
        # Game variables
        self.current_player = "X"
        self.starting_player = "X"  # Track who starts the game
        self.board = ["", "", "", "", "", "", "", "", ""]
        self.game_active = True
        self.scores = {"X": 0, "O": 0, "Tie": 0}
        
        # Create the UI elements
        self.create_header()
        self.create_board()
        self.create_score_display()
        self.create_control_buttons()
        
        # Bind keyboard events
        self.bind_keys()
    
    def create_header(self):
        # Create header frame
        header_frame = tk.Frame(self, bg="#f0f0f0", height=50)
        header_frame.pack(fill="x", padx=10, pady=10)
        
        # Game title
        title_font = font.Font(family="Arial", size=18, weight="bold")
        title = tk.Label(
            header_frame, 
            text="Tic-Tac-Toe", 
            font=title_font,
            bg="#f0f0f0",
            fg="#333333"
        )
        title.pack()
        
        # Current player indicator
        self.player_label = tk.Label(
            header_frame,
            text="Player X's turn",
            font=("Arial", 12),
            bg="#f0f0f0",
            fg="#555555"
        )
        self.player_label.pack(pady=5)
    
    def create_board(self):
        # Create board frame
        self.board_frame = tk.Frame(self, bg="#2c3e50")
        self.board_frame.pack(padx=10, pady=10)
        
        # Create the 3x3 grid of buttons
        self.buttons = []
        for i in range(3):
            for j in range(3):
                index = i * 3 + j
                button = tk.Button(
                    self.board_frame,
                    text="",
                    font=("Arial", 24, "bold"),
                    width=4,
                    height=2,
                    bg="#ffffff",
                    activebackground="#ecf0f1",
                    command=lambda idx=index: self.make_move(idx)
                )
                button.grid(row=i, column=j, padx=3, pady=3)
                self.buttons.append(button)
    
    def create_score_display(self):
        # Create score frame
        score_frame = tk.Frame(self, bg="#f0f0f0")
        score_frame.pack(fill="x", padx=10, pady=10)
        
        # Score labels
        score_font = font.Font(family="Arial", size=12)
        
        # Player X score
        x_frame = tk.Frame(score_frame, bg="#f0f0f0")
        x_frame.pack(side="left", expand=True)
        
        x_label = tk.Label(
            x_frame,
            text="Player X",
            font=score_font,
            bg="#f0f0f0"
        )
        x_label.pack()
        
        self.x_score = tk.Label(
            x_frame,
            text="0",
            font=score_font,
            bg="#f0f0f0"
        )
        self.x_score.pack()
        
        # Tie score
        tie_frame = tk.Frame(score_frame, bg="#f0f0f0")
        tie_frame.pack(side="left", expand=True)
        
        tie_label = tk.Label(
            tie_frame,
            text="Ties",
            font=score_font,
            bg="#f0f0f0"
        )
        tie_label.pack()
        
        self.tie_score = tk.Label(
            tie_frame,
            text="0",
            font=score_font,
            bg="#f0f0f0"
        )
        self.tie_score.pack()
        
        # Player O score
        o_frame = tk.Frame(score_frame, bg="#f0f0f0")
        o_frame.pack(side="left", expand=True)
        
        o_label = tk.Label(
            o_frame,
            text="Player O",
            font=score_font,
            bg="#f0f0f0"
        )
        o_label.pack()
        
        self.o_score = tk.Label(
            o_frame,
            text="0",
            font=score_font,
            bg="#f0f0f0"
        )
        self.o_score.pack()
    
    def create_control_buttons(self):
        # Create control frame
        control_frame = tk.Frame(self, bg="#f0f0f0")
        control_frame.pack(fill="x", padx=10, pady=10)
        
        # New Game button
        new_game_btn = tk.Button(
            control_frame,
            text="New Game",
            font=("Arial", 12),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            activeforeground="white",
            padx=10,
            pady=5,
            command=self.reset_game
        )
        new_game_btn.pack(side="left", padx=5, expand=True)
        
        # Retry button
        retry_btn = tk.Button(
            control_frame,
            text="Retry",
            font=("Arial", 12),
            bg="#9b59b6",
            fg="white",
            activebackground="#8e44ad",
            activeforeground="white",
            padx=10,
            pady=5,
            command=self.retry_game
        )
        retry_btn.pack(side="left", padx=5, expand=True)
        
        # Reset Scores button
        reset_scores_btn = tk.Button(
            control_frame,
            text="Reset Scores",
            font=("Arial", 12),
            bg="#e74c3c",
            fg="white",
            activebackground="#c0392b",
            activeforeground="white",
            padx=10,
            pady=5,
            command=self.reset_scores
        )
        reset_scores_btn.pack(side="left", padx=5, expand=True)
        
        # AI Move button
        ai_move_btn = tk.Button(
            control_frame,
            text="AI Move",
            font=("Arial", 12),
            bg="#2ecc71",
            fg="white",
            activebackground="#27ae60",
            activeforeground="white",
            padx=10,
            pady=5,
            command=self.ai_move
        )
        ai_move_btn.pack(side="left", padx=5, expand=True)
    
    def bind_keys(self):
        # Bind number keys 1-9 to the corresponding cells
        self.bind("1", lambda event: self.make_move(0))
        self.bind("2", lambda event: self.make_move(1))
        self.bind("3", lambda event: self.make_move(2))
        self.bind("4", lambda event: self.make_move(3))
        self.bind("5", lambda event: self.make_move(4))
        self.bind("6", lambda event: self.make_move(5))
        self.bind("7", lambda event: self.make_move(6))
        self.bind("8", lambda event: self.make_move(7))
        self.bind("9", lambda event: self.make_move(8))
        
        # Bind 'n' for new game
        self.bind("n", lambda event: self.reset_game())
        
        # Bind 't' for retry game
        self.bind("t", lambda event: self.retry_game())
        
        # Bind 'r' for reset scores
        self.bind("r", lambda event: self.reset_scores())
        
        # Bind 'a' for AI move
        self.bind("a", lambda event: self.ai_move())
    
    def make_move(self, index):
        # Check if the cell is empty and the game is active
        if self.board[index] == "" and self.game_active:
            # Update the board and button
            self.board[index] = self.current_player
            self.buttons[index].config(
                text=self.current_player,
                fg="#e74c3c" if self.current_player == "X" else "#3498db"
            )
            
            # Check for win or tie
            if self.check_winner():
                self.game_active = False
                self.scores[self.current_player] += 1
                self.update_score_display()
                result = messagebox.askquestion("Game Over", 
                                              f"Player {self.current_player} wins!\n\nDo you want to retry with the same configuration?",
                                              icon="info")
                if result == "yes":
                    self.retry_game()
            elif "" not in self.board:
                self.game_active = False
                self.scores["Tie"] += 1
                self.update_score_display()
                result = messagebox.askquestion("Game Over", 
                                              "It's a tie!\n\nDo you want to retry with the same configuration?",
                                              icon="info")
                if result == "yes":
                    self.retry_game()
            else:
                # Switch player
                self.current_player = "O" if self.current_player == "X" else "X"
                self.player_label.config(text=f"Player {self.current_player}'s turn")
    
    def check_winner(self):
        # Define winning combinations
        win_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
            [0, 4, 8], [2, 4, 6]              # Diagonals
        ]
        
        # Check each winning combination
        for combo in win_combinations:
            if (self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != ""):
                # Highlight the winning combination
                for i in combo:
                    self.buttons[i].config(bg="#2ecc71")
                return True
        
        return False
    
    def update_score_display(self):
        self.x_score.config(text=str(self.scores["X"]))
        self.o_score.config(text=str(self.scores["O"]))
        self.tie_score.config(text=str(self.scores["Tie"]))
    
    def reset_game(self):
        # Reset the board and buttons
        self.board = ["", "", "", "", "", "", "", "", ""]
        for button in self.buttons:
            button.config(text="", bg="#ffffff")
        
        # Reset game state
        self.game_active = True
        self.current_player = "X"
        self.starting_player = "X"  # Reset starting player to X
        self.player_label.config(text=f"Player {self.current_player}'s turn")
    
    def retry_game(self):
        # Reset the board and buttons
        self.board = ["", "", "", "", "", "", "", "", ""]
        for button in self.buttons:
            button.config(text="", bg="#ffffff")
        
        # Reset game state but keep the same starting player
        self.game_active = True
        
        # Toggle starting player for the next game
        self.current_player = self.starting_player
        self.player_label.config(text=f"Player {self.current_player}'s turn")
    
    def reset_scores(self):
        # Reset all scores to zero
        self.scores = {"X": 0, "O": 0, "Tie": 0}
        self.update_score_display()
    
    def ai_move(self):
        # Simple AI: make a random move if it's O's turn
        if self.current_player == "O" and self.game_active:
            # Find all empty cells
            empty_cells = [i for i, cell in enumerate(self.board) if cell == ""]
            
            if empty_cells:
                # Make a random move
                move = random.choice(empty_cells)
                self.make_move(move)

if __name__ == "__main__":
    app = TicTacToe()
    app.mainloop()