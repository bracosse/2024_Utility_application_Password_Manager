import sqlite3
import pyperclip

def search_passwords(value, search_type):
    """Search passwords by title or category."""
    try:
        conn = sqlite3.connect("passwords.db")
        c = conn.cursor()

        # Select only the required columns: title, password, category, expiry_date
        if search_type == "title":
            c.execute("SELECT title, password, category, expiry_date FROM passwords WHERE title = ?", (value,))
        elif search_type == "category":
            c.execute("SELECT title, password, category, expiry_date FROM passwords WHERE category = ?", (value,))

        rows = c.fetchall()
        conn.close()

        return rows

    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
        return []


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