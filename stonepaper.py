import tkinter as tk
from tkinter import messagebox
import random

def determine_winner(user, computer):
    if user == computer:
        return "It's a tie!"
    elif (user == "Rock" and computer == "Scissors") or \
         (user == "Scissors" and computer == "Paper") or \
         (user == "Paper" and computer == "Rock"):
        return "You win!"
    else:
        return "Computer wins!"

def play_game():
    user = user_choice.get()
    if not user:
        messagebox.showwarning("Input Error", "Please choose Rock, Paper, or Scissors.")
        return
    computer = random.choice(["Rock", "Paper", "Scissors"])
    result = determine_winner(user, computer)
    result_label.config(text=f"You chose: {user}\nComputer chose: {computer}\n{result}")

def reset_game():
    user_choice.set("")
    result_label.config(text="")

# GUI setup
root = tk.Tk()
root.title("Rock-Paper-Scissors 🎮")
root.geometry("300x400")
root.resizable(False, False)
root.configure(bg="#f0f8ff")

user_choice = tk.StringVar()

# Title Label
tk.Label(root, text="Choose your move:", font=("Arial", 14, "bold"), bg="#f0f8ff", fg="#4b0082").pack(pady=15)

# Radio Buttons
for option, color in zip(["Rock", "Paper", "Scissors"], ["#FF6347", "#3CB371", "#1E90FF"]):
    tk.Radiobutton(root, text=option, variable=user_choice, value=option,
                   font=("Arial", 12), bg=color, fg="white",
                   selectcolor="#f0f8ff", indicatoron=0, width=20).pack(pady=5)

# Play Button
tk.Button(root, text="Play", command=play_game, font=("Arial", 12, "bold"),
          bg="#FFD700", fg="black", width=20).pack(pady=15)

# Play Again Button
tk.Button(root, text="Play Again", command=reset_game, font=("Arial", 12),
          bg="#FF69B4", fg="white", width=20).pack(pady=5)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 12), fg="#8B0000", bg="#f0f8ff", wraplength=280)
result_label.pack(pady=20)

root.mainloop()