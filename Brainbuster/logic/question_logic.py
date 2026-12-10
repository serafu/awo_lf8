from database.db_connection import get_connection
import random


def get_random_question(category_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM questions
        WHERE category_id = ?
    """, (category_id,))

    questions = cur.fetchall()

    conn.close()

    if not questions:
        return None

    return random.choice(questions)
