import customtkinter as ctk
from tkinter import messagebox
import sqlite3
import sys
import os

# Allow importing register.py from project root
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from register import register_face

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Student Registration")
app.geometry("600x700")
app.resizable(False, False)


# ----------------------------
# Save Student + Capture Face
# ----------------------------
def save_student():

    sid = student_id.get().strip()
    name = student_name.get().strip()
    dept = department.get().strip()
    yr = year.get().strip()
    sec = section.get().strip()
    ph = phone.get().strip()
    mail = email.get().strip()

    if sid == "" or name == "":
        messagebox.showerror(
            "Error",
            "Student ID and Name are required!"
        )
        return

    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE student_id=?",
        (sid,)
    )

    if cursor.fetchone():
        messagebox.showerror(
            "Error",
            "Student ID already exists!"
        )
        conn.close()
        return

    cursor.execute(
        """
        INSERT INTO students
        VALUES (?,?,?,?,?,?,?)
        """,
        (sid, name, dept, yr, sec, ph, mail)
    )

    conn.commit()
    conn.close()

    messagebox.showinfo(
        "Success",
        "Student saved successfully.\n\nCamera will open now."
    )

    # Start Face Registration
    register_face(name)

    messagebox.showinfo(
        "Completed",
        "Face Registration Completed Successfully!"
    )

    # Clear all fields
    student_id.delete(0, "end")
    student_name.delete(0, "end")
    department.delete(0, "end")
    year.delete(0, "end")
    section.delete(0, "end")
    phone.delete(0, "end")
    email.delete(0, "end")


# ----------------------------
# Title
# ----------------------------

title = ctk.CTkLabel(
    app,
    text="Student Registration",
    font=("Arial", 28, "bold")
)
title.pack(pady=20)


# Student ID
ctk.CTkLabel(app, text="Student ID").pack(anchor="w", padx=40)
student_id = ctk.CTkEntry(app, width=500)
student_id.pack(pady=10)

# Student Name
ctk.CTkLabel(app, text="Student Name").pack(anchor="w", padx=40)
student_name = ctk.CTkEntry(app, width=500)
student_name.pack(pady=10)

# Department
ctk.CTkLabel(app, text="Department").pack(anchor="w", padx=40)
department = ctk.CTkEntry(app, width=500)
department.pack(pady=10)

# Year
ctk.CTkLabel(app, text="Year").pack(anchor="w", padx=40)
year = ctk.CTkEntry(app, width=500)
year.pack(pady=10)

# Section
ctk.CTkLabel(app, text="Section").pack(anchor="w", padx=40)
section = ctk.CTkEntry(app, width=500)
section.pack(pady=10)

# Phone
ctk.CTkLabel(app, text="Phone").pack(anchor="w", padx=40)
phone = ctk.CTkEntry(app, width=500)
phone.pack(pady=10)

# Email
ctk.CTkLabel(app, text="Email").pack(anchor="w", padx=40)
email = ctk.CTkEntry(app, width=500)
email.pack(pady=10)

# Button
save_btn = ctk.CTkButton(
    app,
    text="Register Student & Capture Face",
    width=300,
    height=45,
    command=save_student
)
save_btn.pack(pady=30)

app.mainloop()