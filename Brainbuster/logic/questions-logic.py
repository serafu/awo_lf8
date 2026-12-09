from database.db_connection import get_connection


def get_questions(category_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM questions
        WHERE category_id = ?
        """,
        (category_id,)
    )

    questions = cur.fetchall()

    conn.close()

    return questions

