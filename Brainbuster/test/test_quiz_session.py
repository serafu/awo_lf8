from logic.question_logic import get_questions
from logic.category_logic import get_categories
import random

categories = get_categories()

print()
print("===== BRAINBUSTER =====")
print()

for category in categories:
    print(f"{category[0]}. {category[1]}")

print()

category_id = int(input("Choose a category: "))
questions = get_questions(category_id)

random.shuffle(questions)

selected_questions = questions[:5]

score = 0

for i, question in enumerate(selected_questions, start=1):

    print()
    print("=" * 40)
    print(f"Question {i}/{len(selected_questions)}")
    print("=" * 40)
    print()

    print(question[2])
    print()
    print(f"A) {question[3]}")
    print(f"B) {question[4]}")
    print(f"C) {question[5]}")
    print(f"D) {question[6]}")
    print()

    answer = input("Your answer: ").strip().upper()

    if answer == question[7]:
        print("✅ Correct!")
        score += 1
    else:
        print(f"❌ Wrong! Correct answer was {question[7]}")

print()
print("=" * 40)
print(f"FINAL SCORE: {score}/{len(selected_questions)}")
print("=" * 40)
