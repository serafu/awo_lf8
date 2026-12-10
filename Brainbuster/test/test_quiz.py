from logic.question_logic import get_random_question

question = get_random_question(1)

print()
print("Category: Geography")
print()
print(question[2])
print()
print(f"A) {question[3]}")
print(f"B) {question[4]}")
print(f"C) {question[5]}")
print(f"D) {question[6]}")
print()

user_answer = input("Your answer: ").strip().upper()

correct_answer = question[7]

if user_answer == correct_answer:
    print(" Correct!")
else:
    print(f" Wrong! Correct answer was {correct_answer}")
