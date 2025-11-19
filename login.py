import tkinter as tk
from tkinter import messagebox
from prj import generate_password, view_saved_passwords, save_password, search_passwords, delete_password_prompt  # Import backend functions
from front import open_generate_password, open_view_passwords, open_search_passwords, open_delete_password, exit_app  # Import frontend functions
import os
import sys

if getattr(sys, 'frozen', False):
   
    os.chdir(sys._MEIPASS)

# Hardcoded credentials
USERNAME = "admin"
PASSWORD = "123"

def verify_login(username, password):
    """Verify the login credentials."""
    return username == USERNAME and password == PASSWORD

def open_frontend():
    """Open the main frontend window after successful login."""
    root = tk.Tk()
    root.title("Password Manager")
    root.geometry("700x400")

    
    title_label = tk.Label(root, text="Password Manager", font=("Arial", 16, "bold"))
    title_label.pack(pady=20)

  
    generate_button = tk.Button(
        root, text="Generate Password", font=("Arial", 12), 
        command=lambda: open_generate_password(root)
    )
    generate_button.pack(pady=10)

    view_button = tk.Button(
        root, text="View Saved Passwords", font=("Arial", 12), 
        command=lambda: open_view_passwords(root)
    )
    view_button.pack(pady=10)

    search_button = tk.Button(
        root, text="Search Passwords", font=("Arial", 12), 
        command=lambda: open_search_passwords(root)
    )
    search_button.pack(pady=10)

    delete_button = tk.Button(
        root, text="Delete Password", font=("Arial", 12), 
        command=lambda: open_delete_password(root)
    )
    delete_button.pack(pady=10)

   
    root.protocol("WM_DELETE_WINDOW", root.destroy)

    btn_exit = tk.Button(root, text="Exit", font=("Arial", 12), command=lambda: exit_app(root))
    btn_exit.pack(pady=10)

    root.mainloop()

def login_action():
    """Handle the login action."""
    username = username_entry.get()
    password = password_entry.get()

  
    if verify_login(username, password):
        messagebox.showinfo("Success", "Login successful!")
        login_window.destroy()  
        open_frontend()  
    else:
        messagebox.showerror("Error", "Invalid credentials. Please try again.")

#
login_window = tk.Tk()
login_window.title("Login")


username_label = tk.Label(login_window, text="Username:")
username_label.grid(row=0, column=0, padx=10, pady=10)

username_entry = tk.Entry(login_window)
username_entry.grid(row=0, column=1, padx=10, pady=10)

password_label = tk.Label(login_window, text="Password:")
password_label.grid(row=1, column=0, padx=10, pady=10)

password_entry = tk.Entry(login_window, show="*")
password_entry.grid(row=1, column=1, padx=10, pady=10)


login_button = tk.Button(login_window, text="Login", command=login_action)
login_button.grid(row=2, column=0, columnspan=2, pady=10)


login_window.protocol("WM_DELETE_WINDOW", login_window.destroy)


login_window.mainloop()
