import mysql.connector
from config.config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME


def get_connection():
    try:
        connection = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )

        print("✅ Database Connected Successfully!")
        return connection

    except mysql.connector.Error as error:
        print(f"❌ MySQL Error: {error}")
        return None