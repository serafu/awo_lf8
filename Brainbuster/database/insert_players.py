from db_connection import get_connection

conn = get_connection()
cur = conn.cursor()

players = [
    ("Fab", "temp"),
    ("Serafu", "temp"),
    ("Bob", "temp"),
    ("Vlad", "temp")
]

for player in players:

    cur.execute(
        """
        INSERT INTO player (username, password_hash)
        VALUES (?, ?)
        """,
        player
    )

conn.commit()

print("Players inserted!")

conn.close()
