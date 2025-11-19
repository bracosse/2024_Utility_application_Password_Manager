import sqlite3
import secrets
import pyperclip
import string
import random
from datetime import datetime, timedelta
from search import search_passwords
from delete import delete_password_prompt

# Password Generator
def generate_password(length):
    """Generate a random password that includes at least one uppercase letter, one number, and one special character."""
    
   
    RED = '\033[91m'
    RESET = '\033[0m'  # Reset to default color

   
    if length < 8:
        print(f"{RED}Warning: Passwords shorter than 8 characters may not be secure.{RESET}")
    
    while True:
  
        password = ''.join(random.choice(string.ascii_letters + string.digits + string.punctuation) for _ in range(length))
        
        
        if (any(c.isupper() for c in password) and
            any(c.isdigit() for c in password) and
            any(c in string.punctuation for c in password)):
            return password  


def reset_db():
    conn = sqlite3.connect('passwords.db')
    c = conn.cursor()

    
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


def save_password(title, password, category=None):
    """Save the password with an optional category."""
    
   
    if not category:
        category = input("Enter the category for this password (or press Enter to skip): ").strip()
    

    expiry_date = (datetime.now() + timedelta(days=90)).strftime('%Y-%m-%d')

    conn = sqlite3.connect('passwords.db')
    c = conn.cursor()
    c.execute('''
        INSERT INTO passwords (title, password, category, created_at, expiry_date) 
        VALUES (?, ?, ?, CURRENT_TIMESTAMP, ?)
    ''', (title, password, category, expiry_date))
    conn.commit()
    conn.close()
    print(f"Password for '{title}' saved with category '{category}' and expiry date {expiry_date}.")
    
   
    expiry_date_obj = datetime.strptime(expiry_date, '%Y-%m-%d')
    days_left = (expiry_date_obj - datetime.now()).days
    
    if days_left <= 7:
        print(f"Reminder: The password for '{title}' is nearing expiration in {days_left} days.")


def view_saved_passwords(filter_criteria=None, order='asc', category=None):
    conn = sqlite3.connect('passwords.db')
    c = conn.cursor()
    
    
    c.execute('SELECT title, password, category, expiry_date FROM passwords')
    
    saved_passwords = c.fetchall()
    conn.close()
    
    
    return saved_passwords


def copy_to_clipboard(password):
    copy_option = input("Do you want to copy this password to clipboard? (y/n): ").strip().lower()
    if copy_option == 'y':
        pyperclip.copy(password)
        print("Password copied to clipboard.")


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
          
            length = int(input("Enter password length: "))
            password = generate_password(length)
            print(f"Generated password: {password}")

            
            copy_to_clipboard(password)

        
            title = input("Enter a title to save this password: ")
            save_password(title, password)
            print(f"Password for '{title}' saved.")

          
            view_saved_passwords()

        elif choice == '2':
            
            search_passwords()  

        elif choice == '3':
            
            delete_password_prompt() 

        elif choice == '4':
           
            view_passwords()

        elif choice == '5':
          
            print("Goodbye!")
            break

        else:
            print("Invalid option, please choose again.")

if __name__ == "__main__":
    main()
