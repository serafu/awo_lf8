from db_connection import get_connection

conn = get_connection()
cur = conn.cursor()

categories = [
    "Geography",
    "History",
    "Astronomy",
    "General Knowledge"
]

for category in categories:

    cur.execute(
        """
        INSERT INTO category (name)
        VALUES (?)
        """,
        (category,)
    )

conn.commit()

print("Categories inserted!")

conn.close()
