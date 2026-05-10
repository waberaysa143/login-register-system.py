import tkinter as tk
from tkinter import messagebox
import json
import os

# =========================
# LOGIN + REGISTRATION SYSTEM
# =========================

FILE_NAME = "users.json"

# -------------------------
# Create JSON File
# -------------------------
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as file:
            json.dump({}, file)

# -------------------------
# Load Users
# -------------------------
def load_users():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return {}

# -------------------------
# Save Users
# -------------------------
def save_users(users):
    with open(FILE_NAME, "w") as file:
        json.dump(users, file, indent=4)

# -------------------------
# Register Function
# -------------------------
def register():
    username = reg_username.get()
    password = reg_password.get()
    confirm = reg_confirm.get()

    users = load_users()

    # Validation
    if username == "" or password == "" or confirm == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    if username in users:
        messagebox.showerror("Error", "Username already exists!")
        return

    if password != confirm:
        messagebox.showerror("Error", "Passwords do not match!")
        return

    if len(password) < 6:
        messagebox.showerror(
            "Error",
            "Password must be at least 6 characters!"
        )
        return

    # Save User
    users[username] = password
    save_users(users)

    messagebox.showinfo(
        "Success",
        "Registration Successful!"
    )

    # Clear Entries
    reg_username.delete(0, tk.END)
    reg_password.delete(0, tk.END)
    reg_confirm.delete(0, tk.END)

# -------------------------
# Login Function
# -------------------------
def login():
    username = login_username.get()
    password = login_password.get()

    users = load_users()

    if username in users and users[username] == password:
        messagebox.showinfo(
            "Login Success",
            f"Welcome, {username}!"
        )
        open_dashboard(username)
    else:
        messagebox.showerror(
            "Login Failed",
            "Invalid Username or Password"
        )

# -------------------------
# Dashboard Window
# -------------------------
def open_dashboard(username):

    dashboard = tk.Toplevel(root)
    dashboard.title("Dashboard")
    dashboard.geometry("400x250")
    dashboard.configure(bg="#1e293b")

    # Dashboard Title
    title = tk.Label(
        dashboard,
        text="USER DASHBOARD",
        font=("Arial", 20, "bold"),
        bg="#1e293b",
        fg="white"
    )
    title.pack(pady=20)

    # Welcome Text
    welcome = tk.Label(
        dashboard,
        text=f"Welcome, {username}!",
        font=("Arial", 16),
        bg="#1e293b",
        fg="#38bdf8"
    )
    welcome.pack(pady=10)

    # Logout Button
    logout_btn = tk.Button(
        dashboard,
        text="Logout",
        font=("Arial", 12, "bold"),
        bg="#ef4444",
        fg="white",
        width=12,
        command=dashboard.destroy
    )
    logout_btn.pack(pady=20)

# =========================
# MAIN WINDOW
# =========================

create_file()

root = tk.Tk()
root.title("Login and Registration System")
root.geometry("700x450")
root.configure(bg="#0f172a")
root.resizable(False, False)

# -------------------------
# TITLE
# -------------------------
title = tk.Label(
    root,
    text="LOGIN + REGISTRATION SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
)
title.pack(pady=20)

# -------------------------
# FRAMES
# -------------------------
left_frame = tk.Frame(
    root,
    bg="#1e293b",
    bd=3,
    relief="ridge"
)
left_frame.place(x=40, y=90, width=280, height=300)

right_frame = tk.Frame(
    root,
    bg="#1e293b",
    bd=3,
    relief="ridge"
)
right_frame.place(x=380, y=90, width=280, height=300)

# =========================
# LOGIN SECTION
# =========================

login_title = tk.Label(
    left_frame,
    text="LOGIN",
    font=("Arial", 18, "bold"),
    bg="#1e293b",
    fg="white"
)
login_title.pack(pady=10)

# Username
login_user_label = tk.Label(
    left_frame,
    text="Username",
    font=("Arial", 12),
    bg="#1e293b",
    fg="white"
)
login_user_label.pack()

login_username = tk.Entry(
    left_frame,
    font=("Arial", 12),
    width=22
)
login_username.pack(pady=5)

# Password
login_pass_label = tk.Label(
    left_frame,
    text="Password",
    font=("Arial", 12),
    bg="#1e293b",
    fg="white"
)
login_pass_label.pack()

login_password = tk.Entry(
    left_frame,
    show="*",
    font=("Arial", 12),
    width=22
)
login_password.pack(pady=5)

# Login Button
login_btn = tk.Button(
    left_frame,
    text="LOGIN",
    font=("Arial", 12, "bold"),
    bg="#22c55e",
    fg="white",
    width=15,
    command=login
)
login_btn.pack(pady=20)

# ==============