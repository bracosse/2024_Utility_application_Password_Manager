import tkinter as tk
from tkinter import messagebox
from datetime import datetime, timedelta
import random
import string


def generate_password(length=12):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))


def get_expiring_passwords(password_data):
    expiring_passwords = []
    current_date = datetime.now()

    for entry in password_data:
        expiry_date = datetime.strptime(entry['expiry_date'], "%Y-%m-%d")
        if expiry_date - current_date <= timedelta(days=30):
            expiring_passwords.append(entry)
    
    return expiring_passwords


def change_password(entry, password_data, update_password_list):
    new_password = generate_password() 
    entry['password'] = new_password

    
    for idx, data in enumerate(password_data):
        if data['id'] == entry['id']:
            password_data[idx] = entry
            break


    update_password_list()


def show_expiring_passwords(root, password_data, update_password_list):
    expiring_passwords = get_expiring_passwords(password_data)

    if not expiring_passwords:
        messagebox.showinfo("No Expiring Passwords", "No passwords are expiring within 30 days.")
        return

  
    expiring_window = tk.Toplevel(root)
    expiring_window.title("Expiring Passwords")

    for idx, entry in enumerate(expiring_passwords):
        frame = tk.Frame(expiring_window)
        frame.pack(fill='x', pady=5)

        label = tk.Label(frame, text=f"Password: {entry['password']}, Expiry: {entry['expiry_date']}")
        label.pack(side='left')

        change_button = tk.Button(frame, text="Change Password", command=lambda entry=entry: change_password(entry, password_data, update_password_list))
        change_button.pack(side='right')
