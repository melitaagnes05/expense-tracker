from services.auth_service import login, register
from services.menu import dashboard


def main():

    while True:

        print("\n" + "=" * 50)
        print("             EXPENSE TRACKER")
        print("=" * 50)
        print("1. Login")
        print("2. Register")
        print("3. Exit")
        print("=" * 50)

        choice = input("Enter your choice: ")

        if choice == "1":

            user = login()

            if user:
                dashboard(user)

        elif choice == "2":

            register()

        elif choice == "3":

            print("\nThank you for using Expense Tracker!")
            break

        else:

            print("\n❌ Invalid choice.")


if __name__ == "__main__":
    main()