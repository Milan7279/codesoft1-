import tkinter as tk
from PIL import Image, ImageTk
import random

root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("750x600")
root.config(bg="#f0f0f0")

# ---------------- Load Images ----------------
rock_img = ImageTk.PhotoImage(Image.open("rock.png").resize((120, 120)))
paper_img = ImageTk.PhotoImage(Image.open("paper.png").resize((120, 120)))
scissors_img = ImageTk.PhotoImage(Image.open("scissors.png").resize((120, 120)))

images = {"Rock": rock_img, "Paper": paper_img, "Scissors": scissors_img}
choices = ["Rock", "Paper", "Scissors"]

mapping = {"1": "Rock", "2": "Paper", "3": "Scissors"}  # number → choice

# ---------------- Functions ----------------
def play(user_input):
    if user_input not in mapping:  
        result_label.config(text="Invalid choice! Press 1,2,3", fg="black")
        flash_main("yellow")
        return

    user_choice = mapping[user_input]
    user_choice_label.config(text=f"You chose: {user_choice}")
    user_img_label.config(image=images[user_choice])
    animate_computer_choice(user_choice)

def animate_computer_choice(user_choice, count=0):
    """Shuffle animation before computer picks final choice"""
    if count < 10:  # shuffle 10 times
        random_choice = random.choice(choices)
        comp_img_label.config(image=images[random_choice])
        root.after(100, animate_computer_choice, user_choice, count+1)
    else:
        final_choice = random.choice(choices)
        comp_choice_label.config(text=f"Computer chose: {final_choice}")
        comp_img_label.config(image=images[final_choice])
        show_result(user_choice, final_choice)

def show_result(user_choice, computer_choice):
    """Decide Winner"""
    if user_choice == computer_choice:
        result = "It's a Tie! 😐"
        flash_main("yellow")
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win! 🎉"
        flash_main("green")
    else:
        result = "You Lose! 😢"
        flash_main("red")

    result_label.config(text=result)

def flash_main(color):
    """Flash the main window background for 2 seconds"""
    original_color = root.cget("bg")
    root.config(bg=color)
    root.after(2000, lambda: root.config(bg=original_color))

# ---------------- Keyboard Bindings ----------------
def keypress(event):
    play(event.char)

root.bind("<Key>", keypress)

# ---------------- GUI Layout ----------------
title_label = tk.Label(root, text="Rock-Paper-Scissors Game", font=("Arial", 22, "bold"), bg="#f0f0f0")
title_label.pack(pady=15)

# Frame for choices side by side
game_frame = tk.Frame(root, bg="#f0f0f0")
game_frame.pack(pady=20)

# User side
user_side = tk.Frame(game_frame, bg="#f0f0f0")
user_side.grid(row=0, column=0, padx=40)
tk.Label(user_side, text="You", font=("Arial", 16, "bold"), bg="#f0f0f0").pack()
user_img_label = tk.Label(user_side, image=rock_img, bg="#f0f0f0")
user_img_label.pack()
user_choice_label = tk.Label(user_side, text="Choose with 1=Rock, 2=Paper, 3=Scissors", font=("Arial", 12), bg="#f0f0f0")
user_choice_label.pack()

# Computer side
comp_side = tk.Frame(game_frame, bg="#f0f0f0")
comp_side.grid(row=0, column=1, padx=40)
tk.Label(comp_side, text="Computer", font=("Arial", 16, "bold"), bg="#f0f0f0").pack()
comp_img_label = tk.Label(comp_side, image=rock_img, bg="#f0f0f0")
comp_img_label.pack()
comp_choice_label = tk.Label(comp_side, text="Computer is choosing...", font=("Arial", 12), bg="#f0f0f0")
comp_choice_label.pack()

# Result
result_label = tk.Label(root, text="", font=("Arial", 18, "bold"), fg="blue", bg="#f0f0f0")
result_label.pack(pady=20)

# Buttons with images
btn_frame = tk.Frame(root, bg="#f0f0f0")
btn_frame.pack(pady=10)

rock_btn = tk.Button(btn_frame, image=rock_img, command=lambda: play("1"))
rock_btn.grid(row=0, column=0, padx=15)

paper_btn = tk.Button(btn_frame, image=paper_img, command=lambda: play("2"))
paper_btn.grid(row=0, column=1, padx=15)

scissors_btn = tk.Button(btn_frame, image=scissors_img, command=lambda: play("3"))
scissors_btn.grid(row=0, column=2, padx=15)

root.mainloop()
