from services.database import get_connection


def add_expense(user_id):

    category_id = input("Enter Category ID: ").strip()
    amount = input("Enter Amount: ").strip()
    description = input("Enter Description: ").strip()
    expense_date = input("Enter Expense Date (YYYY-MM-DD): ").strip()

    if not category_id.isdigit():
        print("❌ Invalid Category ID.")
        return

    try:
        amount = float(amount)

        if amount <= 0:
            print("❌ Amount must be greater than 0.")
            return

    except ValueError:
        print("❌ Invalid amount.")
        return

    connection = get_connection()

    if not connection:
        return

    cursor = connection.cursor()

    try:

        query = """
        INSERT INTO expenses
        (UserID, CategoryID, Amount, Description, ExpenseDate)
        VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (
                user_id,
                int(category_id),
                amount,
                description,
                expense_date
            )
        )

        connection.commit()

        print("✅ Expense Added Successfully!")

    except Exception as error:

        connection.rollback()
        print(f"❌ Error: {error}")

    finally:

        cursor.close()
        connection.close()


def view_expenses(user_id):

    connection = get_connection()

    if not connection:
        return

    cursor = connection.cursor()

    try:

        query = """
        SELECT
            e.ExpenseID,
            c.CategoryName,
            e.Amount,
            e.Description,
            e.ExpenseDate
        FROM expenses e
        JOIN categories c
            ON e.CategoryID = c.CategoryID
        WHERE e.UserID = %s
        ORDER BY e.ExpenseDate DESC
        """

        cursor.execute(query, (user_id,))

        expenses = cursor.fetchall()

        print("\n" + "=" * 80)
        print("                  EXPENSES")
        print("=" * 80)

        if not expenses:
            print("No expenses found.")
            return

        for expense in expenses:

            print(
                f"ID: {expense[0]} | "
                f"Category: {expense[1]} | "
                f"Amount: ₹{expense[2]:.2f} | "
                f"Description: {expense[3]} | "
                f"Date: {expense[4]}"
            )

    except Exception as error:

        print(f"❌ Error: {error}")

    finally:

        cursor.close()
        connection.close()


def delete_expense(user_id):

    expense_id = input("Enter Expense ID: ").strip()

    if not expense_id.isdigit():
        print("❌ Invalid Expense ID.")
        return

    connection = get_connection()

    if not connection:
        return

    cursor = connection.cursor()

    try:

        query = """
        DELETE FROM expenses
        WHERE ExpenseID = %s AND UserID = %s
        """

        cursor.execute(
            query,
            (int(expense_id), user_id)
        )

        if cursor.rowcount == 0:

            print("❌ Expense not found.")

        else:

            connection.commit()
            print("✅ Expense Deleted Successfully!")

    except Exception as error:

        connection.rollback()
        print(f"❌ Error: {error}")

    finally:

        cursor.close()
        connection.close()


def expense_menu(user_id):

    while True:

        print("\n" + "=" * 50)
        print("           EXPENSE MANAGEMENT")
        print("=" * 50)
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Back")
        print("=" * 50)

        choice = input("Enter your choice: ")

        if choice == "1":

            add_expense(user_id)

        elif choice == "2":

            view_expenses(user_id)

        elif choice == "3":

            delete_expense(user_id)

        elif choice == "4":

            break

        else:

            print("❌ Invalid choice.")