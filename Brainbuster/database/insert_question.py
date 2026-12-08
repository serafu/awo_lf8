from db_connection import get_connection

conn = get_connection()
cur = conn.cursor()

cur.execute("""
INSERT INTO questions (
    category_id,
    question_text,
    answer_a,
    answer_b,
    answer_c,
    answer_d,
    correct_answer
)
VALUES (?, ?, ?, ?, ?, ?, ?)
""", (
   1,
    "What is the capital of Germany?",
    "Berlin",
    "Paris",
    "Madrid",
    "Rome",
    "A"
))

conn.commit()

print("Question inserted!")

conn.close()
