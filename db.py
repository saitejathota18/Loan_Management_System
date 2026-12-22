

import mysql.connector
from mysql.connector import Error


def get_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            port=3306,
            user="root",
            password="root",
            database="loan_management"
        )

        if connection.is_connected():
            print("MySQL connected successfully!")
            return connection

    except Error as e:
        print("Connection failed:", e)

    return None


if __name__ == "__main__":
    connection = get_connection()

    if connection:
        cursor = connection.cursor()
        cursor.execute("SHOW TABLES")

        print("\nTables in loan_management:")

        for table in cursor.fetchall():
            print(table[0])

        cursor.close()
        connection.close()

        print("\nConnection closed.")

