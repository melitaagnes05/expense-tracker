from services.database import get_connection


def add_category():

    category_name = input("Enter Category Name: ").strip()

    if not category_name:
        print("❌ Category name cannot be empty.")
        return

    connection = get_connection()

    if not connection:
        return

    cursor = connection.cursor()

    try:

        query = """
        INSERT INTO categories (CategoryName)
        VALUES (%s)
        """

        cursor.execute(query, (category_name,))
        connection.commit()

        print("✅ Category Added Successfully!")

    except Exception as error:

        connection.rollback()
        print(f"❌ Error: {error}")

    finally:

        cursor.close()
        connection.close()


def view_categories():

    connection = get_connection()

    if not connection:
        return

    cursor = connection.cursor()

    try:

        cursor.execute(
            "SELECT CategoryID, CategoryName FROM categories ORDER BY CategoryID"
        )

        categories = cursor.fetchall()

        print("\n" + "=" * 50)
        print("              CATEGORIES")
        print("=" * 50)

        if not categories:
            print("No categories found.")
            return

        for category in categories:
            print(f"ID: {category[0]} | Name: {category[1]}")

    except Exception as error:

        print(f"❌ Error: {error}")

    finally:

        cursor.close()
        connection.close()


def update_category():

    category_id = input("Enter Category ID: ").strip()
    new_name = input("Enter New Category Name: ").strip()

    if not category_id.isdigit() or not new_name:
        print("❌ Invalid input.")
        return

    connection = get_connection()

    if not connection:
        return

    cursor = connection.cursor()

    try:

        query = """
        UPDATE categories
        SET CategoryName = %s
        WHERE CategoryID = %s
        """

        cursor.execute(query, (new_name, int(category_id)))

        if cursor.rowcount == 0:
            print("❌ Category not found.")
        else:
            connection.commit()
            print("✅ Category Updated Successfully!")

    except Exception as error:

        connection.rollback()
        print(f"❌ Error: {error}")

    finally:

        cursor.close()
        connection.close()


def delete_category():

    category_id = input("Enter Category ID: ").strip()

    if not category_id.isdigit():
        print("❌ Invalid Category ID.")
        return

    connection = get_connection()

    if not connection:
        return

    cursor = connection.cursor()

    try:

        query = """
        DELETE FROM categories
        WHERE CategoryID = %s
        """

        cursor.execute(query, (int(category_id),))

        if cursor.rowcount == 0:
            print("❌ Category not found.")
        else:
            connection.commit()
            print("✅ Category Deleted Successfully!")

    except Exception as error:

        connection.rollback()
        print(f"❌ Error: {error}")

    finally:

        cursor.close()
        connection.close()


def category_menu():

    while True:

        print("\n" + "=" * 50)
        print("          CATEGORY MANAGEMENT")
        print("=" * 50)
        print("1. Add Category")
        print("2. View Categories")
        print("3. Update Category")
        print("4. Delete Category")
        print("5. Back")
        print("=" * 50)

        choice = input("Enter your choice: ")

        if choice == "1":
            add_category()

        elif choice == "2":
            view_categories()

        elif choice == "3":
            update_category()

        elif choice == "4":
            delete_category()

        elif choice == "5":
            break

        else:
            print("❌ Invalid choice.")