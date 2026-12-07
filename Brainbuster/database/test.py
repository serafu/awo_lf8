from database.db_connection import get_connection

try:
    conn = get_connection()

    print("Connected!")

    conn.close()

except Exception as e:
    print(e)
