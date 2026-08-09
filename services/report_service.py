from services.database import get_connection


def financial_summary(user_id):

    connection = get_connection()

    if not connection:
        return

    cursor = connection.cursor()

    try:

        income_query = """
        SELECT COALESCE(SUM(Amount), 0)
        FROM income
        WHERE UserID = %s
        """

        cursor.execute(income_query, (user_id,))
        total_income = cursor.fetchone()[0]

        expense_query = """
        SELECT COALESCE(SUM(Amount), 0)
        FROM expenses
        WHERE UserID = %s
        """

        cursor.execute(expense_query, (user_id,))
        total_expense = cursor.fetchone()[0]

        balance = total_income - total_expense

        print("\n" + "=" * 60)
        print("              FINANCIAL SUMMARY")
        print("=" * 60)
        print(f"Total Income   : ₹{total_income:.2f}")
        print(f"Total Expenses : ₹{total_expense:.2f}")
        print(f"Balance        : ₹{balance:.2f}")
        print("=" * 60)

    except Exception as error:

        print(f"❌ Error: {error}")

    finally:

        cursor.close()
        connection.close()


def category_expense_report(user_id):

    connection = get_connection()

    if not connection:
        return

    cursor = connection.cursor()

    try:

        query = """
        SELECT
            c.CategoryName,
            COALESCE(SUM(e.Amount), 0) AS TotalSpent
        FROM categories c
        LEFT JOIN expenses e
            ON c.CategoryID = e.CategoryID
            AND e.UserID = %s
        GROUP BY c.CategoryID, c.CategoryName
        ORDER BY TotalSpent DESC
        """

        cursor.execute(query, (user_id,))

        records = cursor.fetchall()

        print("\n" + "=" * 60)
        print("          CATEGORY-WISE EXPENSE REPORT")
        print("=" * 60)

        if not records:
            print("No expense records found.")
            return

        for record in records:

            print(
                f"{record[0]} : ₹{record[1]:.2f}"
            )

    except Exception as error:

        print(f"❌ Error: {error}")

    finally:

        cursor.close()
        connection.close()


def budget_report(user_id):

    connection = get_connection()

    if not connection:
        return

    cursor = connection.cursor()

    try:

        query = """
        SELECT
            b.BudgetID,
            c.CategoryName,
            b.Amount AS BudgetAmount,
            COALESCE(SUM(e.Amount), 0) AS SpentAmount
        FROM budgets b
        JOIN categories c
            ON b.CategoryID = c.CategoryID
        LEFT JOIN expenses e
            ON e.CategoryID = b.CategoryID
            AND e.UserID = b.UserID
        WHERE b.UserID = %s
        GROUP BY
            b.BudgetID,
            c.CategoryName,
            b.Amount
        ORDER BY b.BudgetID
        """

        cursor.execute(query, (user_id,))

        records = cursor.fetchall()

        print("\n" + "=" * 75)
        print("                 BUDGET REPORT")
        print("=" * 75)

        if not records:
            print("No budget records found.")
            return

        for record in records:

            budget_amount = record[2]
            spent_amount = record[3]
            remaining = budget_amount - spent_amount

            print(f"""
Budget ID     : {record[0]}
Category      : {record[1]}
Budget Amount : ₹{budget_amount:.2f}
Spent Amount  : ₹{spent_amount:.2f}
Remaining     : ₹{remaining:.2f}
-----------------------------------------------------------
""")

    except Exception as error:

        print(f"❌ Error: {error}")

    finally:

        cursor.close()
        connection.close()


def report_menu(user_id):

    while True:

        print("\n" + "=" * 50)
        print("                REPORTS")
        print("=" * 50)
        print("1. Financial Summary")
        print("2. Category Expense Report")
        print("3. Budget Report")
        print("4. Back")
        print("=" * 50)

        choice = input("Enter your choice: ")

        if choice == "1":

            financial_summary(user_id)

        elif choice == "2":

            category_expense_report(user_id)

        elif choice == "3":

            budget_report(user_id)

        elif choice == "4":

            break

        else:

            print("❌ Invalid choice.")