from db_connection import get_connection

conn = get_connection()
cur = conn.cursor()

category = [
    "Geography",
    "History",
    "Astronomy",
    "General Knowledge"
]

for category in category:
    cur.execute(
        "INSERT INTO Category (CategoryName) VALUES (?)",
        (category,)
    )

conn.commit()

print("Categories inserted!")

conn.close()
