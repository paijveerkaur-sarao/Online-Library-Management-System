import tkinter as tk
from tkinter import simpledialog, messagebox
from db import setup_database
from modules import admin, user


# ---------------- ADMIN DASHBOARD ----------------
def admin_dashboard(root):
    win = tk.Toplevel(root)
    win.title("Admin Dashboard")
    win.geometry("400x400")

    tk.Label(win, text="Admin Dashboard", font=("Arial", 16, "bold")).pack(pady=10)
    tk.Button(win, text="Add Book", width=25, command=lambda: add_book_ui(win)).pack(pady=5)
    tk.Button(win, text="Remove Book", width=25, command=lambda: remove_book_ui(win)).pack(pady=5)
    tk.Button(win, text="Issue Book", width=25, command=lambda: issue_book_ui(win)).pack(pady=5)
    tk.Button(win, text="Return Book", width=25, command=lambda: return_book_ui(win)).pack(pady=5)
    tk.Button(win, text="View Transactions", width=25, command=view_transactions_ui).pack(pady=5)
    tk.Button(win, text="Exit", width=25, command=win.destroy).pack(pady=10)


def add_book_ui(root):
    title = simpledialog.askstring("Add Book", "Enter Title:", parent=root)
    author = simpledialog.askstring("Add Book", "Enter Author:", parent=root)
    genre = simpledialog.askstring("Add Book", "Enter Genre:", parent=root)
    if title and author and genre:
        admin.add_book(title, author, genre)
        messagebox.showinfo("Success", "Book Added!", parent=root)


def remove_book_ui(root):
    book_id = simpledialog.askinteger("Remove Book", "Enter Book ID:", parent=root)
    if book_id:
        admin.remove_book(book_id)
        messagebox.showinfo("Removed", "Book Deleted!", parent=root)


def issue_book_ui(root):
    uid = simpledialog.askinteger("Issue Book", "Enter User ID:", parent=root)
    bid = simpledialog.askinteger("Issue Book", "Enter Book ID:", parent=root)
    if uid and bid:
        admin.issue_book(uid, bid)
        messagebox.showinfo("Issued", "Book Issued!", parent=root)


def return_book_ui(root):
    tid = simpledialog.askinteger("Return Book", "Enter Transaction ID:", parent=root)
    if tid:
        admin.return_book(tid)
        messagebox.showinfo("Returned", "Book Returned!", parent=root)


def view_transactions_ui():
    records = admin.view_transactions()
    if records:
        msg = "\n".join([
            f"{r['TransactionID']} | User:{r['UserID']} | Book:{r['BookID']} | Issue:{r['IssueDate']} | Return:{r['ReturnDate'] or '---'} | {r['Status']}"
            for r in records
        ])
    else:
        msg = "No Transactions Found."
    messagebox.showinfo("Transactions", msg)


# ---------------- USER DASHBOARD ----------------
def user_dashboard(root):
    win = tk.Toplevel(root)
    win.title("User Dashboard")
    win.geometry("400x400")

    tk.Label(win, text="User Dashboard", font=("Arial", 16, "bold")).pack(pady=10)
    tk.Button(win, text="Search Book", width=25, command=lambda: search_book_ui(win)).pack(pady=10)
    tk.Button(win, text="Exit", width=25, command=win.destroy).pack(pady=10)


def search_book_ui(root):
    keyword = simpledialog.askstring("Search Book", "Enter Keyword:", parent=root)
    if keyword:
        data = user.search_book(keyword)
        if data:
            msg = "\n".join([f"{r['BookID']}: {r['Title']} by {r['Author']} ({r['Genre']}) [{r['Availability']}]" for r in data])
        else:
            msg = "No books found."
        messagebox.showinfo("Books", msg, parent=root)


# ---------------- LOGIN WINDOW ----------------
def login():
    setup_database()

    # Create ONE root window and hide it
    root = tk.Tk()
    root.withdraw()

    # Create the visible login window
    login_window = tk.Toplevel(root)
    login_window.title("Login")
    login_window.geometry("300x250")

    tk.Label(login_window, text="Online Library System", font=("Arial", 14, "bold")).pack(pady=10)
    tk.Label(login_window, text="Username:").pack()
    username_entry = tk.Entry(login_window)
    username_entry.pack()

    tk.Label(login_window, text="Password:").pack()
    password_entry = tk.Entry(login_window, show="*")
    password_entry.pack()

    tk.Label(login_window, text="Role:").pack()
    role_var = tk.StringVar(value="User")
    tk.OptionMenu(login_window, role_var, "Admin", "User").pack()

    def check_login():
        uname = username_entry.get()
        pwd = password_entry.get()
        role = role_var.get()

        if uname == "admin" and pwd == "1234" and role == "Admin":
            login_window.destroy()
            admin_dashboard(root)
        elif role == "User":
            login_window.destroy()
            user_dashboard(root)
        else:
            messagebox.showerror("Error", "Invalid credentials!")

    tk.Button(login_window, text="Login", command=check_login, width=20).pack(pady=10)

    # Start the event loop
    root.mainloop()


if __name__ == "__main__":
    login()
