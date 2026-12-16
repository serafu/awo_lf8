import tkinter as tk

from logic.question_logic import get_random_question, get_questions
def show_categories():

    title.config(text="Select Category")

    start_button.pack_forget()

    geo_button.pack(pady=10)
    astronomy_button.pack(pady=10)
    history_button.pack(pady=10)
    general_knowledge_button.pack(pady=10)

def select_category(category_id):

    question = get_random_question(category_id)

    title.config(text="BrainBuster")

    geo_button.pack_forget()
    astronomy_button.pack_forget()
    history_button.pack_forget()
    general_knowledge_button.pack_forget()

    question_label.config(text=question[2])

    question_label.pack(pady=40)
    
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
    command=show_categories
)

start_button.pack()

geo_button = tk.Button(
    root,
    text="Geography",
    width=20,
    command=lambda: select_category(1)
)

astronomy_button = tk.Button(
    root,
    text="Astronomy",
    width=20,
    command=lambda: select_category(3)
)

history_button = tk.Button(
    root,
    text="History",
    width=20,
    command=lambda: select_category(2)
)

general_knowledge_button = tk.Button(
    root,
    text="General Knowledge",
    width=20,
    command=lambda: select_category(4)
)

question_label = tk.Label(
    root,
    text="",
    font=("Arial", 16),
    wraplength=700
)

root.mainloop()
