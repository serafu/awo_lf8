print("test")
import mariadb

def get_connection():
    return mariadb.connect(
        host="192.168.137.102",
        port=3306,
        user="root",
        password="1234",
        database="brainbuster",
    )

if __name__ == "__main__":
    try:
        conn = get_connection()
        print("Verbindung erfolgreich!")
        conn.close()
    except mariadb.Error as e:
        print(f"Fehler: {e}")
