from services.database import get_connection


def add_budget(user_id):

    category_id = input("Enter Category ID: ").strip()
    amount = input("Enter Budget Amount: ").strip()
    month = input("Enter Month (1-12): ").strip()
    year = input("Enter Year: ").strip()

    if not category_id.isdigit():
        print("❌ Invalid Category ID.")
        return

    try:
        amount = float(amount)

        if amount <= 0:
            print("❌ Budget amount must be greater than 0.")
            return

    except ValueError:
        print("❌ Invalid amount.")
        return

    if not month.isdigit() or not 1 <= int(month) <= 12:
        print("❌ Month must be between 1 and 12.")
        return

    if not year.isdigit() or len(year) != 4:
        print("❌ Invalid year.")
        return

    connection = get_connection()

    if not connection:
        return

    cursor = connection.cursor()

    try:

        query = """
        INSERT INTO budgets
        (UserID, CategoryID, Amount, Month, Year)
        VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (
                user_id,
                int(category_id),
                amount,
                int(month),
                int(year)
            )
        )

        connection.commit()

        print("✅ Budget Added Successfully!")

    except Exception as error:

        connection.rollback()
        print(f"❌ Error: {error}")

    finally:

        cursor.close()
        connection.close()


def view_budgets(user_id):

    connection = get_connection()

    if not connection:
        return

    cursor = connection.cursor()

    try:

        query = """
        SELECT
            b.BudgetID,
            c.CategoryName,
            b.Amount,
            b.Month,
            b.Year
        FROM budgets b
        JOIN categories c
            ON b.CategoryID = c.CategoryID
        WHERE b.UserID = %s
        ORDER BY b.Year DESC, b.Month DESC
        """

        cursor.execute(query, (user_id,))

        budgets = cursor.fetchall()

        print("\n" + "=" * 75)
        print("                     BUDGETS")
        print("=" * 75)

        if not budgets:
            print("No budgets found.")
            return

        for budget in budgets:

            print(
                f"ID: {budget[0]} | "
                f"Category: {budget[1]} | "
                f"Budget: ₹{budget[2]:.2f} | "
                f"Month: {budget[3]} | "
                f"Year: {budget[4]}"
            )

    except Exception as error:

        print(f"❌ Error: {error}")

    finally:

        cursor.close()
        connection.close()


def delete_budget(user_id):

    budget_id = input("Enter Budget ID: ").strip()

    if not budget_id.isdigit():
        print("❌ Invalid Budget ID.")
        return

    connection = get_connection()

    if not connection:
        return

    cursor = connection.cursor()

    try:

        query = """
        DELETE FROM budgets
        WHERE BudgetID = %s AND UserID = %s
        """

        cursor.execute(
            query,
            (
                int(budget_id),
                user_id
            )
        )

        if cursor.rowcount == 0:

            print("❌ Budget not found.")

        else:

            connection.commit()
            print("✅ Budget Deleted Successfully!")

    except Exception as error:

        connection.rollback()
        print(f"❌ Error: {error}")

    finally:

        cursor.close()
        connection.close()


def budget_menu(user_id):

    while True:

        print("\n" + "=" * 50)
        print("              BUDGET MANAGEMENT")
        print("=" * 50)
        print("1. Add Budget")
        print("2. View Budgets")
        print("3. Delete Budget")
        print("4. Back")
        print("=" * 50)

        choice = input("Enter your choice: ")

        if choice == "1":

            add_budget(user_id)

        elif choice == "2":

            view_budgets(user_id)

        elif choice == "3":

            delete_budget(user_id)

        elif choice == "4":

            break

        else:

            print("❌ Invalid choice.")