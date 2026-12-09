from database.db_connection import get_connection


def get_categories():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM category
    """)

    categories = cur.fetchall()

    conn.close()

    return categories
