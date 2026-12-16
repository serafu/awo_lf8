import tkinter as tk
from logic.question_logic import get_random_question

current_question = None

score = 0
questions_answered = 0
max_questions = 5

def show_categories():

    title.config(text="Select Category")

    start_button.pack_forget()

    geo_button.pack(pady=10)
    astronomy_button.pack(pady=10)
    history_button.pack(pady=10)
    general_knowledge_button.pack(pady=10)


def check_answer(choice):

    global score
    global questions_answered

    if current_question is None:
        return

    correct_answer = current_question[7]

    if choice == correct_answer:

        score += 1

        title.config(text="✅ Correct!")

    else:

        title.config(
            text=f"❌ Wrong! Correct answer: {correct_answer}"
        )

    questions_answered += 1

    score_label.config(
        text=f"Score: {score} | Question: {questions_answered}/5"
    )

    if questions_answered >= max_questions:

        show_results()

    else:

        load_question()

def load_question():

    global current_question

    question = get_random_question(current_category)

    current_question = question

    if question is None:
        return

    title.config(text="BrainBuster")

    question_label.config(text=question[2])

    answer_a.config(text=question[3])
    answer_b.config(text=question[4])
    answer_c.config(text=question[5])
    answer_d.config(text=question[6])

def select_category(category_id):

    global current_question
    global current_category
    current_category = category_id

    question = get_random_question(category_id)

    print("INSIDE FUNCTION")
    print(question)

    if question is None:
        return

    current_question = question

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

def show_results():

    question_label.pack_forget()

    answer_a.pack_forget()
    answer_b.pack_forget()
    answer_c.pack_forget()
    answer_d.pack_forget()

    medal = "🥉 Bronze"

    if score >= 3:
        medal = "🥈 Silver"

    if score == 5:
        medal = "🥇 Gold"

    title.config(text="Quiz Complete!")

    question_label.config(
        text=f"Final Score: {score}/5\n\n{medal}"
    )

    question_label.pack(pady=50)
    
root = tk.Tk()
root.title("BrainBuster")
root.geometry("800x600")


title = tk.Label(
    root,
    text="BrainBuster",
    font=("Arial", 28, "bold")
)

title.pack(pady=50)

score_label = tk.Label(
    root,
    text="Score: 0 | Question: 0/5",
    font=("Arial", 12)
)

score_label.pack()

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


answer_a = tk.Button(
    root,
    width=30,
    command=lambda: check_answer("A")
)

answer_b = tk.Button(
    root,
    width=30,
    command=lambda: check_answer("B")
)

answer_c = tk.Button(
    root,
    width=30,
    command=lambda: check_answer("C")
)

answer_d = tk.Button(
    root,
    width=30,
    command=lambda: check_answer("D")
)


root.mainloop()
