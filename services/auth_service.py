import bcrypt

from services.database import get_connection


def register():

    username = input("Enter Username: ").strip()
    password = input("Enter Password: ").strip()

    if not username or not password:
        print("❌ Username and password cannot be empty.")
        return False

    connection = get_connection()

    if not connection:
        return False

    cursor = connection.cursor()

    try:

        hashed_password = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        query = """
        INSERT INTO users (Username, Password)
        VALUES (%s, %s)
        """

        cursor.execute(
            query,
            (username, hashed_password)
        )

        connection.commit()

        print("✅ Registration Successful!")
        return True

    except Exception as error:

        connection.rollback()

        print(f"❌ Registration Error: {error}")
        return False

    finally:

        cursor.close()
        connection.close()


def login():

    username = input("Enter Username: ").strip()
    password = input("Enter Password: ").strip()

    connection = get_connection()

    if not connection:
        return None

    cursor = connection.cursor()

    try:

        query = """
        SELECT UserID, Username, Password
        FROM users
        WHERE Username = %s
        """

        cursor.execute(query, (username,))

        user = cursor.fetchone()

        if user:

            stored_password = user[2]

            if bcrypt.checkpw(
                password.encode("utf-8"),
                stored_password.encode("utf-8")
            ):

                print("\n✅ Login Successful!")
                print(f"Welcome {user[1]}!")

                return {
                    "UserID": user[0],
                    "Username": user[1]
                }

        print("\n❌ Invalid Username or Password")
        return None

    except Exception as error:

        print(f"❌ Login Error: {error}")
        return None

    finally:

        cursor.close()
        connection.close()