
import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="loan_management"
    )

    print("Database connected successfully!")

    conn.close()

except mysql.connector.Error as e:
    print("Connection error:", e)
