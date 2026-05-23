"""
TIC TAC TOE GAME
A complete two-player Tic Tac Toe game with GUI
"""

import tkinter as tk
from tkinter import messagebox

# ==================== SETUP WINDOW ====================
def show_setup_window():
    """First window where players enter names and choose game settings"""
    
    def start_game():
        """Validate inputs and start the game"""
        # Get player names
        p1_name = entry_p1.get().strip()
        p2_name = entry_p2.get().strip()
        
        # Get game choices
        symbol = symbol_var.get()
        starter = starter_var.get()
        
        # Validate inputs
        if not p1_name or not p2_name:
            messagebox.showerror("Error", "Please enter both player names")
            return
        
        if not symbol:
            messagebox.showerror("Error", "Please choose X or O")
            return
        
        if not starter:
            messagebox.showerror("Error", "Please choose who starts first")
            return
        
        # Determine who starts (convert "Player 1"/"Player 2" to actual names)
        if starter == "Player 1":
            first_player = p1_name
        else:
            first_player = p2_name
        
        # Close setup window
        setup.destroy()
        
        # Start the game with chosen settings
        create_game_window(p1_name, p2_name, symbol, first_player)
    
    # Create the setup window
    setup = tk.Tk()
    setup.title("Tic Tac Toe - Setup")
    setup.geometry("350x450")
    setup.configure(bg="#f0f8ff")
    setup.resizable(False, False)
    
    # Title
    title = tk.Label(setup, text="TIC TAC TOE", 
                    font=("Arial", 24, "bold"),
                    bg="#f0f8ff", fg="#0066cc")
    title.pack(pady=20)
    
    # Player 1
    tk.Label(setup, text="Player 1 Name:", 
            font=("Arial", 12), bg="#f0f8ff").pack()
    entry_p1 = tk.Entry(setup, font=("Arial", 12), width=25)
    entry_p1.pack(pady=5)
    entry_p1.insert(0, "Alice")
    
    # Player 2
    tk.Label(setup, text="Player 2 Name:", 
            font=("Arial", 12), bg="#f0f8ff").pack(pady=(10,0))
    entry_p2 = tk.Entry(setup, font=("Arial", 12), width=25)
    entry_p2.pack(pady=5)
    entry_p2.insert(0, "Bob")
    
    # Symbol choice
    tk.Label(setup, text="Player 1 plays as:", 
            font=("Arial", 12), bg="#f0f8ff").pack(pady=(15,0))
    
    symbol_var = tk.StringVar(value="X")
    
    symbol_frame = tk.Frame(setup, bg="#f0f8ff")
    symbol_frame.pack()
    
    tk.Radiobutton(symbol_frame, text="X", variable=symbol_var, 
                  value="X", font=("Arial", 11), bg="#f0f8ff").pack(side="left", padx=10)
    tk.Radiobutton(symbol_frame, text="O", variable=symbol_var, 
                  value="O", font=("Arial", 11), bg="#f0f8ff").pack(side="left", padx=10)
    
    # Who starts
    tk.Label(setup, text="Who starts first?", 
            font=("Arial", 12), bg="#f0f8ff").pack(pady=(15,0))
    
    starter_var = tk.StringVar(value="Player 1")
    
    starter_frame = tk.Frame(setup, bg="#f0f8ff")
    starter_frame.pack()
    
    tk.Radiobutton(starter_frame, text="Player 1", variable=starter_var, 
                  value="Player 1", font=("Arial", 11), bg="#f0f8ff").pack(side="left", padx=10)
    tk.Radiobutton(starter_frame, text="Player 2", variable=starter_var, 
                  value="Player 2", font=("Arial", 11), bg="#f0f8ff").pack(side="left", padx=10)
    
    # START BUTTON (This was missing!)
    start_btn = tk.Button(setup, text="START GAME", 
                         font=("Arial", 14, "bold"),
                         command=start_game,
                         bg="#0066cc", fg="white",
                         padx=30, pady=10)
    start_btn.pack(pady=30)
    
    setup.mainloop()

# ==================== GAME WINDOW ====================
def create_game_window(player1, player2, symbol1, starter):
    """Main game window where players play Tic Tac Toe"""
    
    # Initialize game state
    current_player = starter
    scores = {player1: 0, player2: 0}
    
    # Determine symbols
    if symbol1 == "X":
        symbols = {player1: "X", player2: "O"}
        colors = {player1: "blue", player2: "red"}
    else:
        symbols = {player1: "O", player2: "X"}
        colors = {player1: "red", player2: "blue"}
    
    # Create main window
    game = tk.Tk()
    game.title("Tic Tac Toe")
    game.geometry("420x520")
    game.configure(bg="#f0f8ff")
    game.resizable(False, False)
    
    # Game board representation
    board = [""] * 9
    buttons = []
    
    # Update score and turn display
    def update_display():
        score_text = f"{player1}: {scores[player1]}  |  {player2}: {scores[player2]}"
        score_label.config(text=score_text)
        
        turn_text = f"{current_player}'s Turn ({symbols[current_player]})"
        turn_label.config(text=turn_text)
    
    # Check if someone won
    def check_winner():
        # All possible winning combinations
        win_patterns = [
            [0,1,2], [3,4,5], [6,7,8],  # Rows
            [0,3,6], [1,4,7], [2,5,8],  # Columns
            [0,4,8], [2,4,6]            # Diagonals
        ]
        
        # Check each pattern
        for pattern in win_patterns:
            a, b, c = pattern
            if board[a] == board[b] == board[c] != "":
                # Highlight winning squares
                for index in pattern:
                    buttons[index].config(bg="lightgreen")
                
                # Update score
                scores[current_player] += 1
                update_display()
                
                # Show win message
                messagebox.showinfo("Winner!", f"{current_player} Wins!")
                return True
        
        # Check for draw
        if "" not in board:
            messagebox.showinfo("Draw", "It's a Tie!")
            return True
        
        return False
    
    # Handle button click
    def on_click(index):
        nonlocal current_player
        
        # If square is empty
        if board[index] == "":
            # Place player's symbol
            board[index] = symbols[current_player]
            buttons[index].config(text=symbols[current_player], 
                                 fg=colors[current_player])
            
            # Check if game is over
            if check_winner():
                return
            
            # Switch players
            if current_player == player1:
                current_player = player2
            else:
                current_player = player1
            
            update_display()
    
    # Reset the board for new round
    def reset_board():
        nonlocal current_player
        
        # Reset to starting player
        current_player = starter
        
        # Clear board
        for i in range(9):
            board[i] = ""
            buttons[i].config(text="", bg="SystemButtonFace")
        
        update_display()
    
    # Create game UI
    
    # Title
    title = tk.Label(game, text="TIC TAC TOE", 
                    font=("Arial", 24, "bold"),
                    bg="#f0f8ff", fg="#0066cc")
    title.pack(pady=10)
    
    # Player info
    player_info = tk.Label(game, 
                          text=f"{player1} ({symbols[player1]}) vs {player2} ({symbols[player2]})",
                          font=("Arial", 12),
                          bg="#f0f8ff", fg="#333333")
    player_info.pack()
    
    # Score display
    score_label = tk.Label(game, text="", 
                          font=("Arial", 14, "bold"),
                          bg="#f0f8ff", fg="#0066cc")
    score_label.pack(pady=5)
    
    # Turn display
    turn_label = tk.Label(game, text="", 
                         font=("Arial", 12),
                         bg="#f0f8ff", fg="#333333")
    turn_label.pack()
    
    # Game board (3x3 grid)
    board_frame = tk.Frame(game, bg="#f0f8ff")
    board_frame.pack(pady=20)
    
    # Create 9 buttons for the grid
    for i in range(9):
        btn = tk.Button(board_frame, text="", 
                       font=("Arial", 28, "bold"),
                       width=3, height=1,
                       command=lambda idx=i: on_click(idx),
                       bg="white", relief="raised", borderwidth=2)
        btn.grid(row=i//3, column=i%3, padx=5, pady=5)
        buttons.append(btn)
    
    # Button frame for controls
    button_frame = tk.Frame(game, bg="#f0f8ff")
    button_frame.pack(pady=15)
    
    # Reset button
    reset_btn = tk.Button(button_frame, text="New Round", 
                         font=("Arial", 12),
                         command=reset_board,
                         bg="#4CAF50", fg="white",
                         padx=20, pady=8, width=12)
    reset_btn.grid(row=0, column=0, padx=10)
    
    # New Game button (go back to setup)
    new_game_btn = tk.Button(button_frame, text="New Game", 
                            font=("Arial", 12),
                            command=game.destroy,
                            bg="#2196F3", fg="white",
                            padx=20, pady=8, width=12)
    new_game_btn.grid(row=0, column=1, padx=10)
    
    # Quit button
    quit_btn = tk.Button(button_frame, text="Quit", 
                        font=("Arial", 12),
                        command=lambda: game.destroy(),
                        bg="#f44336", fg="white",
                        padx=20, pady=8, width=12)
    quit_btn.grid(row=0, column=2, padx=10)
    
    # Initialize display
    update_display()
    
    # Start the game
    game.mainloop()

# ==================== START THE PROGRAM ====================
if __name__ == "__main__":
    show_setup_window()