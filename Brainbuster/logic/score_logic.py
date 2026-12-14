from database.db_connection import get_connection


def save_score(player_id, points):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO scores (
            player_id,
            points
        )
        VALUES (?, ?)
    """, (player_id, points))

    conn.commit()
    conn.close()
