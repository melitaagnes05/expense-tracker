from services.category_service import category_menu
from services.expense_service import expense_menu
from services.income_service import income_menu
from services.budget_service import budget_menu
from services.report_service import report_menu


def dashboard(user):

    user_id = user["UserID"]

    while True:

        print("\n" + "=" * 60)
        print("                EXPENSE TRACKER")
        print("=" * 60)
        print(f"Welcome, {user['Username']}!")
        print("=" * 60)

        print("1. Category Management")
        print("2. Expense Management")
        print("3. Income Management")
        print("4. Budget Management")
        print("5. Reports")
        print("6. Logout")
        print("=" * 60)

        choice = input("Enter your choice: ")

        if choice == "1":

            category_menu()

        elif choice == "2":

            expense_menu(user_id)

        elif choice == "3":

            income_menu(user_id)

        elif choice == "4":

            budget_menu(user_id)

        elif choice == "5":

            report_menu(user_id)

        elif choice == "6":

            print("\n✅ Logged Out Successfully!")
            break

        else:

            print("\n❌ Invalid choice.")