import tkinter as tk

def start_quiz():
    print("Quiz Started")

root = tk.Tk()
root.title("BrainBuster")
root.geometry("800x600")

title = tk.Label(
    root,
    text="BrainBuster",
    font=("Arial", 28, "bold")
)

title.pack(pady=50)

start_button = tk.Button(
    root,
    text="Start Quiz",
    font=("Arial", 16),
    width=15,
    command=start_quiz
)

start_button.pack()

root.mainloop()
