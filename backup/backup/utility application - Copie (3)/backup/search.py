import sqlite3
import pyperclip

def search_passwords():
    """Search for saved passwords by title or category."""
    print("Do you want to search by:")
    print("1. Title")
    print("2. Category")

    choice = input("Enter 1 for title or 2 for category: ").strip()

    if choice == '1':
        title = input("Enter the title to search: ").strip()
        search_by_title(title)
    elif choice == '2':
        category = input("Enter the category to search: ").strip()
        search_by_category(category)
    else:
        print("Invalid option. Please enter '1' for title or '2' for category.")

def search_by_title(title):
    """Search passwords by title."""
    try:
        conn = sqlite3.connect('passwords.db')
        c = conn.cursor()

        # Query to search for an exact match for the title
        c.execute("SELECT * FROM passwords WHERE title = ?", (title,))
        rows = c.fetchall()

        if rows:
            print("\nMatching password(s):")
            for row in rows:
                print(f"Title: {row[0]}\nPassword: {row[1]}\nCategory: {row[2]}\n")

            # Ask if user wants to copy a password to clipboard
            copy_choice = input("Do you want to copy any of the passwords to clipboard? (y/n): ").strip().lower()
            if copy_choice == 'y':
                password_to_copy = input("Enter the password title to copy to clipboard: ").strip()
                copy_password_to_clipboard(password_to_copy, rows)
        else:
            print(f"No password found with the title '{title}'.")

        conn.close()

    except sqlite3.Error as e:
        print(f"An error occurred: {e}")

def search_by_category(category):
    """Search passwords by category."""
    try:
        conn = sqlite3.connect('passwords.db')
        c = conn.cursor()

        # Query to search for an exact match for the category
        c.execute("SELECT * FROM passwords WHERE category = ?", (category,))
        rows = c.fetchall()

        if rows:
            print("\nMatching password(s):")
            for row in rows:
                print(f"Title: {row[0]}\nPassword: {row[1]}\nCategory: {row[2]}\n")

            # Ask if user wants to copy a password to clipboard
            copy_choice = input("Do you want to copy any of the passwords to clipboard? (y/n): ").strip().lower()
            if copy_choice == 'y':
                password_to_copy = input("Enter the password title to copy to clipboard: ").strip()
                copy_password_to_clipboard(password_to_copy, rows)
        else:
            print(f"No password found in the category '{category}'.")

        conn.close()

    except sqlite3.Error as e:
        print(f"An error occurred: {e}")

def copy_password_to_clipboard(password_title, rows):
    """Copy the selected password to clipboard."""
    for row in rows:
        if row[0] == password_title:
            pyperclip.copy(row[1])  # Copy the password to clipboard
            print(f"Password for '{password_title}' copied to clipboard.")
            return
    print(f"No password found with the title '{password_title}'.")