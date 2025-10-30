import tkinter as tk
import random

class GuessNumberGame:
    def __init__(self, master):
        self.master = master
        master.title("Guess the Number Game")
        master.geometry("300x200")
        
        self.number = random.randint(1, 100)
        self.tries = 0

        self.label = tk.Label(master, text="Guess a number between 1 and 100:")
        self.label.pack(pady=10)

        self.entry = tk.Entry(master)
        self.entry.pack()

        self.button = tk.Button(master, text="Guess", command=self.check_guess)
        self.button.pack(pady=5)

        self.result = tk.Label(master, text="")
        self.result.pack(pady=10)

        self.reset_button = tk.Button(master, text="Restart", command=self.reset_game)
        self.reset_button.pack(pady=5)

    def check_guess(self):
        try:
            guess = int(self.entry.get())
            self.tries += 1
            if guess < self.number:
                self.result.config(text="Too low! Try again.")
            elif guess > self.number:
                self.result.config(text="Too high! Try again.")
            else:
                self.result.config(text=f"Congratulations! You guessed it in {self.tries} tries.")
        except ValueError:
            self.result.config(text="Please enter a valid number.")

    def reset_game(self):
        self.number = random.randint(1, 100)
        self.tries = 0
        self.result.config(text="")
        self.entry.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    game = GuessNumberGame(root)
    root.mainloop()