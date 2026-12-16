import tkinter as tk
from tkinter import messagebox
import os

# ----------------------------
# Login Function
# ----------------------------
# ----------------------------
# Login Function
# ----------------------------
def login():

    username = username_entry.get()
    password = password_entry.get()

    if username == "503" and password == "503":

        messagebox.showinfo("Success", "Login Successful!")

        current_folder = os.path.dirname(os.path.abspath(__file__))

        python_file = os.path.join(current_folder, "food_delivery.py")
        powerbi_file = os.path.join(current_folder, "Food_Delivery_Analytics.pbix")

        root.destroy()

        if os.path.exists(python_file):
            os.system(f'python "{python_file}"')
        else:
            messagebox.showerror("Error", "food_delivery.py not found!")
            return

        if os.path.exists(powerbi_file):
            os.startfile(powerbi_file)
        else:
            messagebox.showerror("Error", "Power BI file not found!")

    else:

        messagebox.showerror(
            "Login Failed",
            "Invalid Username or Password!"
        )

# ----------------------------
# Main Window
# ----------------------------

root = tk.Tk()
root.title("Food Delivery Analytics Login")

# Full Screen
root.state("zoomed")

# Background Color
root.configure(bg="#D6F0FF")

# ----------------------------
# Login Panel
# ----------------------------

frame = tk.Frame(
    root,
    bg="white",
    padx=50,
    pady=50,
    bd=5,              # Border thickness
    relief="solid",    # Solid border
    highlightbackground="#003366",
    highlightthickness=3
)

frame.place(relx=0.5, rely=0.5, anchor="center")

# ----------------------------
# Title
# ----------------------------

title = tk.Label(
    frame,
    text="🍔 Food Delivery Analytics",
    font=("Arial", 24, "bold"),
    fg="#003366",
    bg="white"
)
title.pack(pady=10)

subtitle = tk.Label(
    frame,
    text="Login to Continue",
    font=("Arial", 13),
    bg="white",
    fg="gray"
)
subtitle.pack(pady=10)

# ----------------------------
# Username
# ----------------------------

tk.Label(
    frame,
    text="Username",
    font=("Arial",12,"bold"),
    bg="white"
).pack(anchor="w")

username_entry = tk.Entry(
    frame,
    font=("Arial",16),
    width=30,
    bd=3,
    relief="solid"
)
username_entry.pack(pady=8)

# ----------------------------
# Password
# ----------------------------

tk.Label(
    frame,
    text="Password",
    font=("Arial",12,"bold"),
    bg="white"
).pack(anchor="w")

password_entry = tk.Entry(
    frame,
    show="*",
    font=("Arial",16),
    width=30,
    bd=3,
    relief="solid"
)
password_entry.pack(pady=8)

# ----------------------------
# Login Button
# ----------------------------

login_btn = tk.Button(
    frame,
    text="LOGIN",
    command=login,
    bg="#28A745",
    fg="white",
    font=("Arial",13,"bold"),
    width=20,
    cursor="hand2"
)

login_btn.pack(pady=20)

# ----------------------------
# Footer
# ----------------------------

footer = tk.Label(
    root,
    text="Developed by Annam Supriya | Food Delivery Analytics Project",
    font=("Arial",11),
    bg="#D6F0FF",
    fg="black"
)

footer.pack(side="bottom", pady=20)

root.mainloop()