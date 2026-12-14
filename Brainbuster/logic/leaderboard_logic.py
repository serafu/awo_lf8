from database.db_connection import get_connection


def get_leaderboard():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            p.username,
            s.points
        FROM scores s
        JOIN player p
            ON p.player_id = s.player_id
        ORDER BY s.points DESC
    """)

    leaderboard = cur.fetchall()

    conn.close()

    return leaderboard
