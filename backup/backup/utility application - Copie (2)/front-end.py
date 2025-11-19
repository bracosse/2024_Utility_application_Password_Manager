import tkinter as tk
import pyperclip
from tkinter import messagebox
from prj import generate_password, view_saved_passwords, save_password, search_passwords, delete_password_prompt  # Import backend functions

# Function to open the Generate Password screen
import pyperclip

# Function to open the Generate Password screen
def open_generate_password():
    def generate_and_save():
        try:
            length = int(entry_length.get())
            password = generate_password(length)
            title = entry_title.get().strip()
            category = entry_category.get().strip()
            
            if not title:
                messagebox.showerror("Error", "Title cannot be empty.")
                return
            
            save_password(title, password, category)  # Updated to include category
            messagebox.showinfo("Success", f"Password for '{title}' saved successfully!")
            
            # Ask if the user wants to copy the password to clipboard
            copy_option = messagebox.askyesno("Copy Password", f"Do you want to copy the password for '{title}' to clipboard?")
            if copy_option:
                pyperclip.copy(password)
                messagebox.showinfo("Success", "Password copied to clipboard.")
            
            window_generate.destroy()
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number for password length.")

    window_generate = tk.Toplevel(root)
    window_generate.title("Generate Password")
    window_generate.geometry("400x300")

    tk.Label(window_generate, text="Password Length:", font=("Arial", 12)).pack(pady=5)
    entry_length = tk.Entry(window_generate, font=("Arial", 12))
    entry_length.pack(pady=5)

    tk.Label(window_generate, text="Title for Password:", font=("Arial", 12)).pack(pady=5)
    entry_title = tk.Entry(window_generate, font=("Arial", 12))
    entry_title.pack(pady=5)

    tk.Label(window_generate, text="Category for Password:", font=("Arial", 12)).pack(pady=5)
    entry_category = tk.Entry(window_generate, font=("Arial", 12))
    entry_category.pack(pady=5)

    btn_generate = tk.Button(window_generate, text="Generate & Save", font=("Arial", 12), command=generate_and_save)
    btn_generate.pack(pady=10)


# Function to view saved passwords
def open_view_passwords():
    window_view = tk.Toplevel(root)
    window_view.title("View Passwords")
    window_view.geometry("1100x500")

    tk.Label(window_view, text="Saved Passwords", font=("Arial", 16, "bold")).pack(pady=10)

    # Creating a frame for the password list
    frame = tk.Frame(window_view)
    frame.pack(padx=20, pady=10, fill="both", expand=True)

    # Add scroll bar to the frame
    canvas = tk.Canvas(frame)
    scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    # Create a frame to hold all password widgets inside the canvas
    password_frame = tk.Frame(canvas)

    # Add the frame to the canvas
    canvas.create_window((0, 0), window=password_frame, anchor="nw")

    # Place the scrollbar in the window
    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)

    saved_passwords = view_saved_passwords()  # Get saved passwords from backend
    if saved_passwords:
        row_count = 0
        for title, password, category, expiry_date in saved_passwords:
            # Title Label
            title_label = tk.Label(password_frame, text=f"Title: {title}", font=("Arial", 12, "bold"), anchor="w", width=30)
            title_label.grid(row=row_count, column=0, padx=10, pady=5, sticky="w")

            # Category Label
            category_label = tk.Label(password_frame, text=f"Category: {category or 'None'}", font=("Arial", 12, "bold"), anchor="w", width=30)
            category_label.grid(row=row_count, column=1, padx=10, pady=5, sticky="w")

            # Expiry Date Label
            expiry_label = tk.Label(password_frame, text=f"Expiry: {expiry_date}", font=("Arial", 12, "bold"), anchor="w", width=30)
            expiry_label.grid(row=row_count, column=2, padx=10, pady=5, sticky="w")

            # Copy Password Button
            copy_button = tk.Button(password_frame, text="Copy", font=("Arial", 10), command=lambda pw=password: copy_to_clipboard(pw))
            copy_button.grid(row=row_count, column=3, padx=10, pady=5)

            row_count += 1

        # Update scroll region
        password_frame.update_idletasks()
        canvas.config(scrollregion=canvas.bbox("all"))
    else:
        no_password_label = tk.Label(window_view, text="No passwords saved yet.", font=("Arial", 12, "italic"))
        no_password_label.pack(pady=20)

# Function to copy password to clipboard
def copy_to_clipboard(password):
    pyperclip.copy(password)
    messagebox.showinfo("Success", "Password copied to clipboard.")

# Function to search passwords
def open_search_passwords():
    """Open the search passwords window."""
    def perform_search():
        search_value = entry_search_value.get().strip()
        search_type = search_type_var.get()

        if not search_value:
            messagebox.showerror("Error", "Please enter a value to search.")
            return

        results = search_passwords(search_value, search_type)  # Call the backend search function

        # Create a results window
        window_results = tk.Toplevel(root)
        window_results.title("Search Results")
        window_results.geometry("600x400")

        if results:
            # Add scrollable text area to display results
            frame = tk.Frame(window_results)
            frame.pack(fill="both", expand=True)

            canvas = tk.Canvas(frame)
            scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
            canvas.configure(yscrollcommand=scrollbar.set)

            results_frame = tk.Frame(canvas)
            canvas.create_window((0, 0), window=results_frame, anchor="nw")

            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")

            for idx, (title, password, category, expiry_date) in enumerate(results):
                tk.Label(results_frame, text=f"Title: {title}", font=("Arial", 12, "bold")).grid(row=idx, column=0, sticky="w", padx=10, pady=5)
                tk.Label(results_frame, text=f"Category: {category or 'None'}", font=("Arial", 12)).grid(row=idx, column=1, sticky="w", padx=10, pady=5)
                tk.Label(results_frame, text=f"Expiry: {expiry_date or 'N/A'}", font=("Arial", 12)).grid(row=idx, column=2, sticky="w", padx=10, pady=5)

                # Add a copy button for each result
                tk.Button(results_frame, text="Copy", command=lambda pw=password: copy_to_clipboard(pw)).grid(row=idx, column=3, padx=10, pady=5)

            # Update the scroll region
            results_frame.update_idletasks()
            canvas.config(scrollregion=canvas.bbox("all"))
        else:
            tk.Label(window_results, text="No matching passwords found.", font=("Arial", 14, "italic")).pack(pady=20)

    # Create the search window
    window_search = tk.Toplevel(root)
    window_search.title("Search Passwords")
    window_search.geometry("400x300")

    tk.Label(window_search, text="Search by:", font=("Arial", 12)).pack(pady=5)

    # Search type options (title or category)
    search_type_var = tk.StringVar(value="title")
    tk.Radiobutton(window_search, text="Title", variable=search_type_var, value="title", font=("Arial", 12)).pack(pady=5)
    tk.Radiobutton(window_search, text="Category", variable=search_type_var, value="category", font=("Arial", 12)).pack(pady=5)

    tk.Label(window_search, text="Enter value to search:", font=("Arial", 12)).pack(pady=5)
    entry_search_value = tk.Entry(window_search, font=("Arial", 12))
    entry_search_value.pack(pady=5)

    tk.Button(window_search, text="Search", font=("Arial", 12), command=perform_search).pack(pady=10)



# Helper function to copy passwords
def copy_to_clipboard(password):
    """Copy a password to the clipboard."""
    pyperclip.copy(password)
    messagebox.showinfo("Success", "Password copied to clipboard!")


# Function to delete passwords
def open_delete_password():
    def delete_password():
        delete_value = entry_delete_value.get().strip()
        delete_type = delete_type_var.get()  # Get the selected delete type (title or category)

        if not delete_value:
            messagebox.showerror("Error", "Please enter a title or category to delete.")
            return

        confirmation = messagebox.askyesno("Delete Password", f"Are you sure you want to delete the password for '{delete_value}'?")
        if confirmation:
            # Call the backend delete function with the selected delete type
            success = delete_password_prompt(delete_value, delete_type)  
            if success:
                messagebox.showinfo("Success", f"Password for '{delete_value}' deleted.")
            else:
                messagebox.showerror("Error", f"No password found with the {delete_type} '{delete_value}'.")

            window_delete.destroy()

    # Create delete window
    window_delete = tk.Toplevel(root)
    window_delete.title("Delete Password")
    window_delete.geometry("400x250")

    tk.Label(window_delete, text="Enter password title or category to delete:", font=("Arial", 12)).pack(pady=10)
    entry_delete_value = tk.Entry(window_delete, font=("Arial", 12))
    entry_delete_value.pack(pady=10)

    # Create a dropdown to choose delete type (title or category)
    delete_type_var = tk.StringVar(value="title")
    delete_type_menu = tk.OptionMenu(window_delete, delete_type_var, "title", "category")
    delete_type_menu.pack(pady=10)

    btn_delete = tk.Button(window_delete, text="Delete", font=("Arial", 12), command=delete_password)
    btn_delete.pack(pady=10)


# Create the main application window
root = tk.Tk()
root.title("Password Manager")
root.geometry("400x300")

# Add a title label
title_label = tk.Label(root, text="Password Manager", font=("Arial", 16, "bold"))
title_label.pack(pady=20)

# Add buttons for each feature
generate_button = tk.Button(root, text="Generate Password", font=("Arial", 12), command=open_generate_password)
generate_button.pack(pady=10)

view_button = tk.Button(root, text="View Saved Passwords", font=("Arial", 12), command=open_view_passwords)
view_button.pack(pady=10)

search_button = tk.Button(root, text="Search Passwords", font=("Arial", 12), command=open_search_passwords)
search_button.pack(pady=10)

delete_button = tk.Button(root, text="Delete Password", font=("Arial", 12), command=open_delete_password)
delete_button.pack(pady=10)

# Start the Tkinter event loop
root.mainloop()