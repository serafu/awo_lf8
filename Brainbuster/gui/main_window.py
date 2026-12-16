import tkinter as tk
from logic.question_logic import get_random_question


def show_categories():

    title.config(text="Select Category")

    start_button.pack_forget()

    geo_button.pack(pady=10)
    astronomy_button.pack(pady=10)
    history_button.pack(pady=10)
    general_knowledge_button.pack(pady=10)


def select_category(category_id):

    question = get_random_question(category_id)

    print("INSIDE FUNCTION")
    print(question)

    if question is None:
        return

    title.config(text="BrainBuster")

    geo_button.pack_forget()
    astronomy_button.pack_forget()
    history_button.pack_forget()
    general_knowledge_button.pack_forget()

    question_label.config(text=question[2])

    answer_a.config(text=question[3])
    answer_b.config(text=question[4])
    answer_c.config(text=question[5])
    answer_d.config(text=question[6])

    question_label.pack(pady=30)

    answer_a.pack(pady=5)
    answer_b.pack(pady=5)
    answer_c.pack(pady=5)
    answer_d.pack(pady=5)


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
    command=show_categories
)

start_button.pack()


geo_button = tk.Button(
    root,
    text="Geography",
    width=20,
    command=lambda: select_category(5)
)

astronomy_button = tk.Button(
    root,
    text="Astronomy",
    width=20,
    command=lambda: select_category(7)
)

history_button = tk.Button(
    root,
    text="History",
    width=20,
    command=lambda: select_category(6)
)

general_knowledge_button = tk.Button(
    root,
    text="General Knowledge",
    width=20,
    command=lambda: select_category(8)
)


question_label = tk.Label(
    root,
    text="",
    font=("Arial", 16),
    wraplength=700
)


answer_a = tk.Button(root, width=30)
answer_b = tk.Button(root, width=30)
answer_c = tk.Button(root, width=30)
answer_d = tk.Button(root, width=30)


root.mainloop()
