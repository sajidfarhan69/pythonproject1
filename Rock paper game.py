import tkinter as tk

# ---------------- Window Setup ---------------- #
root = tk.Tk()
root.title("Rock, Paper, Scissors (2 Player)")
root.geometry("430x500")
root.config(bg="#0F172A")
root.resizable(False, False)

# ---------------- Helper ---------------- #
def create_button(frame, text, bg, fg, command=None):
    return tk.Button(
        frame,
        text=text,
        font=("Poppins", 14, "bold"),
        bg=bg,
        fg=fg,
        width=6,
        height=2,
        relief="flat",
        activebackground=bg,
        activeforeground="white",
        cursor="hand2",
        command=command
    )

# ---------------- Frame Border ---------------- #
main_frame = tk.Frame(root, bg="#1E293B", highlightbackground="#00E6FF", highlightthickness=3)
main_frame.pack(padx=20, pady=25, fill="both", expand=True)

# ---------------- Title ---------------- #
title_label = tk.Label(
    main_frame,
    text="🎮 Rock, Paper, Scissors 🎮",
    font=("Poppins", 16, "bold"),
    bg="#1E293B",
    fg="#F8FAFC"
)
title_label.pack(pady=(20, 10))

# ---------------- Player Labels ---------------- #
turn_label = tk.Label(
    main_frame,
    text="Player 1: Choose your move",
    font=("Poppins", 13, "bold"),
    bg="#1E293B",
    fg="#CBD5E1"
)
turn_label.pack(pady=5)

# ---------------- Game Logic ---------------- #
player1_choice = None
player2_choice = None
turn = 1

def handle_choice(choice):
    global player1_choice, player2_choice, turn

    if turn == 1:
        player1_choice = choice
        turn = 2
        turn_label.config(text="Player 2: Choose your move", fg="#38BDF8")
    else:
        player2_choice = choice
        check_winner()

def check_winner():
    global player1_choice, player2_choice, turn

    if player1_choice == player2_choice:
        result = "It's a Tie! 🤝"
        color = "#EAB308"
    elif (player1_choice == "Rock" and player2_choice == "Scissors") or \
         (player1_choice == "Paper" and player2_choice == "Rock") or \
         (player1_choice == "Scissors" and player2_choice == "Paper"):
        result = f"🏆 Player 1 Wins! ({player1_choice} beats {player2_choice})"
        color = "#22C55E"
    else:
        result = f"🏆 Player 2 Wins! ({player2_choice} beats {player1_choice})"
        color = "#EF4444"

    result_label.config(text=result, fg=color)
    turn_label.config(text="Game Over!", fg=color)
    turn = 0

# ---------------- Buttons ---------------- #
button_frame = tk.Frame(main_frame, bg="#1E293B")
button_frame.pack(pady=10)

rock_btn = create_button(button_frame, "✊", "#F97316", "white", lambda: handle_choice("Rock"))
rock_btn.grid(row=0, column=0, padx=10)

paper_btn = create_button(button_frame, "✋", "#06B6D4", "white", lambda: handle_choice("Paper"))
paper_btn.grid(row=0, column=1, padx=10)

scissors_btn = create_button(button_frame, "✌️", "#8B5CF6", "white", lambda: handle_choice("Scissors"))
scissors_btn.grid(row=0, column=2, padx=10)

# ---------------- Result ---------------- #
result_label = tk.Label(
    main_frame,
    text="Make your choices!",
    font=("Poppins", 13, "bold"),
    bg="#1E293B",
    fg="#E2E8F0"
)
result_label.pack(pady=15)

# ---------------- Reset ---------------- #
def reset_game():
    global player1_choice, player2_choice, turn
    player1_choice = None
    player2_choice = None
    turn = 1
    result_label.config(text="Make your choices!", fg="#E2E8F0")
    turn_label.config(text="Player 1: Choose your move", fg="#CBD5E1")

reset_btn = tk.Button(
    main_frame,
    text="🔄 Reset",
    command=reset_game,
    font=("Poppins", 12, "bold"),
    bg="#94A3B8",
    fg="white",
    relief="flat",
    padx=10,
    pady=5,
    cursor="hand2",
)
reset_btn.pack(pady=5)

# ---------------- Footer ---------------- #
footer = tk.Label(
    main_frame,
    text="Made by Sajid Farhan 💡",
    bg="#1E293B",
    fg="#94A3B8",
    font=("Poppins", 9)
)
footer.pack(side="bottom", pady=10)

root.mainloop()
