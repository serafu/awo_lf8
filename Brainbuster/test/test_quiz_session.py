from logic.question_logic import get_questions
import random

print("Choose a category:")
print("1. Geography")
print("2. History")
print("3. Astronomy")
print("4. General Knowledge")

category_id = int(input("Enter category number: "))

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
