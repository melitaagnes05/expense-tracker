from services.database import get_connection


def add_income(user_id):

    amount = input("Enter Amount: ").strip()
    source = input("Enter Income Source: ").strip()
    income_date = input("Enter Income Date (YYYY-MM-DD): ").strip()

    try:
        amount = float(amount)

        if amount <= 0:
            print("❌ Amount must be greater than 0.")
            return

    except ValueError:
        print("❌ Invalid amount.")
        return

    if not source:
        print("❌ Income source cannot be empty.")
        return

    if not income_date:
        print("❌ Income date cannot be empty.")
        return

    connection = get_connection()

    if not connection:
        return

    cursor = connection.cursor()

    try:

        query = """
        INSERT INTO income
        (UserID, Amount, Source, IncomeDate)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (
                user_id,
                amount,
                source,
                income_date
            )
        )

        connection.commit()

        print("✅ Income Added Successfully!")

    except Exception as error:

        connection.rollback()
        print(f"❌ Error: {error}")

    finally:

        cursor.close()
        connection.close()


def view_income(user_id):

    connection = get_connection()

    if not connection:
        return

    cursor = connection.cursor()

    try:

        query = """
        SELECT
            IncomeID,
            Amount,
            Source,
            IncomeDate
        FROM income
        WHERE UserID = %s
        ORDER BY IncomeDate DESC
        """

        cursor.execute(query, (user_id,))

        records = cursor.fetchall()

        print("\n" + "=" * 70)
        print("                    INCOME")
        print("=" * 70)

        if not records:
            print("No income records found.")
            return

        for record in records:

            print(
                f"ID: {record[0]} | "
                f"Amount: ₹{record[1]:.2f} | "
                f"Source: {record[2]} | "
                f"Date: {record[3]}"
            )

    except Exception as error:

        print(f"❌ Error: {error}")

    finally:

        cursor.close()
        connection.close()


def delete_income(user_id):

    income_id = input("Enter Income ID: ").strip()

    if not income_id.isdigit():
        print("❌ Invalid Income ID.")
        return

    connection = get_connection()

    if not connection:
        return

    cursor = connection.cursor()

    try:

        query = """
        DELETE FROM income
        WHERE IncomeID = %s AND UserID = %s
        """

        cursor.execute(
            query,
            (
                int(income_id),
                user_id
            )
        )

        if cursor.rowcount == 0:

            print("❌ Income record not found.")

        else:

            connection.commit()
            print("✅ Income Deleted Successfully!")

    except Exception as error:

        connection.rollback()
        print(f"❌ Error: {error}")

    finally:

        cursor.close()
        connection.close()


def income_menu(user_id):

    while True:

        print("\n" + "=" * 50)
        print("             INCOME MANAGEMENT")
        print("=" * 50)
        print("1. Add Income")
        print("2. View Income")
        print("3. Delete Income")
        print("4. Back")
        print("=" * 50)

        choice = input("Enter your choice: ")

        if choice == "1":

            add_income(user_id)

        elif choice == "2":

            view_income(user_id)

        elif choice == "3":

            delete_income(user_id)

        elif choice == "4":

            break

        else:

            print("❌ Invalid choice.")