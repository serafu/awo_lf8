from logic.question_logic import get_random_question

score = 0

for i in range(5):

    question = get_random_question(1)

    print()
    print(f"Question {i+1}")
    print()
    print(question[2])

    print(f"A) {question[3]}")
    print(f"B) {question[4]}")
    print(f"C) {question[5]}")
    print(f"D) {question[6]}")

    answer = input("Your answer: ").strip().upper()

    if answer == question[7]:
        print(" Correct!")
        score += 1
    else:
        print(f" Wrong! Correct answer was {question[7]}")

print()
print(f"Final Score: {score}/5")
