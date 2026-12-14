from database.db_connection import get_connection


def get_leaderboard():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            p.username,
            s.points,
            s.played_at
        FROM scores s
        JOIN player p
            ON s.player_id = p.player_id
        ORDER BY s.points DESC
    """)

    leaderboard = cur.fetchall()

    conn.close()

    return leaderboard
