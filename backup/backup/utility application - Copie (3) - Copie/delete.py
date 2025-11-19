import sqlite3

def delete_password_prompt(value, delete_type):
    """Delete a password entry by title or category."""
    try:
        conn = sqlite3.connect("passwords.db")
        c = conn.cursor()

        # Check if the delete_type is title or category and execute the appropriate query
        if delete_type == "title":
            c.execute("SELECT * FROM passwords WHERE title = ?", (value,))
        elif delete_type == "category":
            c.execute("SELECT * FROM passwords WHERE category = ?", (value,))

        result = c.fetchone()

        if not result:
            conn.close()
            return False  # No such entry exists

        # Delete the password based on the specified type (title or category)
        if delete_type == "title":
            c.execute("DELETE FROM passwords WHERE title = ?", (value,))
        elif delete_type == "category":
            c.execute("DELETE FROM passwords WHERE category = ?", (value,))

        conn.commit()
        conn.close()
        return True  # Successfully deleted

    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
        return False  # Error occurred
