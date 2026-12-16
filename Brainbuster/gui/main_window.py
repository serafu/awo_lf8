import tkinter as tk

root = tk.Tk()

root.title("BrainBuster")

root.geometry("600x400")

title = tk.Label(
    root,
    text="BRAINBUSTER",
    font=("Arial", 24, "bold")
)

title.pack(pady=20)

root.mainloop()
