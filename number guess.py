import tkinter as tk
from tkinter import messagebox
import random

class NumberGuessGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🎯 Number Guessing Game")
        self.root.geometry("400x400")
        self.root.config(bg="#eaf6f6")

        self.secret_number = random.randint(1, 100)
        self.attempts = 0

        tk.Label(root, text="Guess the Number (1-100)", font=("Arial", 16, "bold"), bg="#eaf6f6", fg="#0077b6").pack(pady=20)

        self.entry = tk.Entry(root, font=("Arial", 14), width=10, justify="center")
        self.entry.pack(pady=10)

        tk.Button(root, text="Check Guess", font=("Arial", 12), bg="#00b4d8", fg="white", command=self.check_guess).pack(pady=10)

        tk.Button(root, text="Restart Game", font=("Arial", 12), bg="#48cae4", command=self.restart_game).pack(pady=5)

        self.result_label = tk.Label(root, text="", font=("Arial", 13), bg="#eaf6f6", fg="#023e8a")
        self.result_label.pack(pady=20)

        self.attempt_label = tk.Label(root, text="Attempts: 0", font=("Arial", 11), bg="#eaf6f6", fg="#03045e")
        self.attempt_label.pack(pady=10)

    def check_guess(self):
        try:
            guess = int(self.entry.get())
            self.attempts += 1
            self.attempt_label.config(text=f"Attempts: {self.attempts}")

            if guess < self.secret_number:
                self.result_label.config(text="📉 Too low! Try again.", fg="#ff595e")
            elif guess > self.secret_number:
                self.result_label.config(text="📈 Too high! Try again.", fg="#ff595e")
            else:
                messagebox.showinfo("🎉 Congratulations!", f"You guessed it in {self.attempts} attempts!")
                self.result_label.config(text=f"✅ Correct! The number was {self.secret_number}", fg="#06d6a0")
        except ValueError:
            messagebox.showwarning("Invalid Input", "Please enter a valid number!")

    def restart_game(self):
        self.secret_number = random.randint(1, 100)
        self.attempts = 0
        self.entry.delete(0, tk.END)
        self.result_label.config(text="", fg="black")
        self.attempt_label.config(text="Attempts: 0")
        messagebox.showinfo("🔁 Game Restarted", "New number generated! Try again.")

if __name__ == "__main__":
    root = tk.Tk()
    game = NumberGuessGame(root)
    root.mainloop()
