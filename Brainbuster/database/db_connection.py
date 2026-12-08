print("START")

import mariadb

print("IMPORT OK")


def get_connection():
    print("INSIDE FUNCTION")

    return mariadb.connect(
        host="192.168.137.157",
        port=3306,
        user="brainbuster",
        password="1234",
        database="brainbuster"
    )


print("BEFORE MAIN")

if __name__ == "__main__":

    print("MAIN EXECUTED")

    try:

        conn = get_connection()

        print("VERBINDUNG ERFOLGREICH!")

        conn.close()

    except Exception as e:

        print("ERROR:")
        print(e)
