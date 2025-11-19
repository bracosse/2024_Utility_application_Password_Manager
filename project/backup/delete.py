import sqlite3

def delete_password(db_name, delete_by, value):
    """Delete passwords from the database by title or category."""
    try:
        conn = sqlite3.connect(db_name)  # Connect to the database
        c = conn.cursor()

        if delete_by == 'title':
            # Check if the password with the specified title exists
            c.execute("SELECT * FROM passwords WHERE title = ?", (value,))
            rows = c.fetchall()
            if rows:
                # Delete password(s) with the specified title
                c.execute("DELETE FROM passwords WHERE title = ?", (value,))
                print(f"Password(s) with title '{value}' have been deleted.")
            else:
                print(f"No password found with title '{value}'.")

        elif delete_by == 'category':
            # Check if there are any passwords under the specified category
            c.execute("SELECT * FROM passwords WHERE category = ?", (value,))
            rows = c.fetchall()
            if rows:
                # Delete all passwords with the specified category
                c.execute("DELETE FROM passwords WHERE category = ?", (value,))
                print(f"All passwords in category '{value}' have been deleted.")
            else:
                print(f"No passwords found in category '{value}'.")

        else:
            print("Invalid option. Please enter 'title' or 'category'.")
            return

        # Commit the changes and close the connection
        conn.commit()
        conn.close()

    except sqlite3.Error as e:
        print(f"An error occurred: {e}")

def delete_password_prompt():
    """Prompt the user to delete passwords by title or category."""
    print("Choose an option to delete passwords:")
    print("1. Delete by title")
    print("2. Delete by category")
    
    choice = input("Enter 1 to delete by title or 2 to delete by category: ").strip()

    if choice == '1':
        title = input("Enter the title to delete: ").strip()
        delete_password('passwords.db', 'title', title)  # Pass the db name here
    elif choice == '2':
        category = input("Enter the category to delete: ").strip()
        delete_password('passwords.db', 'category', category)  # Pass the db name here
    else:
        print("Invalid choice, please enter 1 or 2.")
