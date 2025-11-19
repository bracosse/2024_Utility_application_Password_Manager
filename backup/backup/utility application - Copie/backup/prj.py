import sqlite3
import secrets
import pyperclip
import string
import random
from datetime import datetime, timedelta
from search import search_passwords  # Import the search function
from delete import delete_password_prompt  # Import the delete function

# Step 1: Password Generator
# Function to generate a secure password with required complexity
def generate_password(length):
    """Generate a random password that includes at least one uppercase letter, one number, and one special character."""
    
    # ANSI escape sequence for red text
    RED = '\033[91m'
    RESET = '\033[0m'  # Reset to default color

    # Check if the length is sufficient for complexity
    if length < 8:
        print(f"{RED}Warning: Passwords shorter than 8 characters may not be secure.{RESET}")
    
    while True:
        # Generate a random password using the characters defined
        password = ''.join(random.choice(string.ascii_letters + string.digits + string.punctuation) for _ in range(length))
        
        # Check if the password contains at least one uppercase, one digit, and one special character
        if (any(c.isupper() for c in password) and
            any(c.isdigit() for c in password) and
            any(c in string.punctuation for c in password)):
            return password  # Return the password if it meets the criteria

# Step 2: Reset Database and Create Table
def reset_db():
    conn = sqlite3.connect('passwords.db')
    c = conn.cursor()

    # Create the table if it does not exist
    c.execute('''
        CREATE TABLE IF NOT EXISTS passwords (
            title TEXT,
            password TEXT,
            category TEXT,
            created_at TEXT,
            expiry_date TEXT
        )
    ''')

    conn.commit()
    conn.close()
    print("Database and table schema are ready.")

# Step 3: Save Password with Optional Category
def save_password(title, password):
    category = input("Enter a category for this password (or leave empty if none): ").strip()
    if not category:
        category = None
    # Calculate expiry date (90 days from now)
    expiry_date = (datetime.now() + timedelta(days=90)).strftime('%Y-%m-%d')

    conn = sqlite3.connect('passwords.db')
    c = conn.cursor()
    c.execute('''
        INSERT INTO passwords (title, password, category, created_at, expiry_date) 
        VALUES (?, ?, ?, CURRENT_TIMESTAMP, ?)
    ''', (title, password, category, expiry_date))
    conn.commit()
    conn.close()
    print(f"Password for '{title}' saved with expiry date {expiry_date}.")
    
    # Check if the password is nearing expiry (e.g., within 7 days)
    expiry_date_obj = datetime.strptime(expiry_date, '%Y-%m-%d')
    days_left = (expiry_date_obj - datetime.now()).days
    
    if days_left <= 7:
        print(f"Reminder: The password for '{title}' is nearing expiration in {days_left} days.")

# Step 4: View Saved Passwords and Write to File
def view_saved_passwords():
    conn = sqlite3.connect('passwords.db')
    c = conn.cursor()
    c.execute('SELECT title, password, category FROM passwords')
    saved_passwords = c.fetchall()

    with open('saved_passwords.txt', 'w') as file:
        if saved_passwords:
            file.write("Saved Passwords:\n")
            for title, password, category in saved_passwords:
                file.write(f"Title: {title}, Password: {password}, Category: {category or 'None'}\n")
        else:
            file.write("No passwords saved yet.\n")
    
    conn.close()
    print("Saved passwords have been written to 'saved_passwords.txt'.")
    if not saved_passwords:
        print("No passwords saved yet.")

# Step 5: Copy to Clipboard (with prompt)
def copy_to_clipboard(password):
    copy_option = input("Do you want to copy this password to clipboard? (y/n): ").strip().lower()
    if copy_option == 'y':
        pyperclip.copy(password)
        print("Password copied to clipboard.")

# Step 6: View All Passwords in Database
def view_passwords():
    conn = sqlite3.connect('passwords.db')
    c = conn.cursor()

    c.execute("SELECT * FROM passwords")
    rows = c.fetchall()

    if rows:
        for row in rows:
            print(row)
    else:
        print("No passwords saved yet.")

    conn.close()

# Step 7: Main Program
def main():
    # Run this only once when the program starts (do not reset the DB every time)
    reset_db()

    while True:
        print("Welcome to the Password Manager!")
        
        print("\nOptions:")
        print("1. Generate and save a password")
        print("2. Search for a password")
        print("3. Delete a password")
        print("4. View all saved passwords")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == '1':
            # Generate a password
            length = int(input("Enter password length: "))
            password = generate_password(length)
            print(f"Generated password: {password}")

            # Ask if the user wants to copy the password
            copy_to_clipboard(password)

            # Save the password
            title = input("Enter a title to save this password: ")
            save_password(title, password)
            print(f"Password for '{title}' saved.")

            # Write saved passwords to file
            view_saved_passwords()

        elif choice == '2':
            # Search for saved passwords
            search_passwords()  # Call the imported function

        elif choice == '3':
            # Delete a password
            delete_password_prompt()  # Call the delete function

        elif choice == '4':
            # View all saved passwords
            view_passwords()

        elif choice == '5':
            # Exit the program
            print("Goodbye!")
            break

        else:
            print("Invalid option, please choose again.")

if __name__ == "__main__":
    main()
