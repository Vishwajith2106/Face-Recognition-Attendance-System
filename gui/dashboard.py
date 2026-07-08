import customtkinter as ctk

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title("Student Registration")
app.geometry("600x700")

title = ctk.CTkLabel(
    app,
    text="Student Registration",
    font=("Arial",30,"bold")
)

title.pack(pady=20)

# -------------------------
# Student ID
# -------------------------

ctk.CTkLabel(app,text="Student ID").pack(anchor="w",padx=40)

student_id = ctk.CTkEntry(app,width=500)
student_id.pack(pady=10)

# -------------------------
# Student Name
# -------------------------

ctk.CTkLabel(app,text="Student Name").pack(anchor="w",padx=40)

student_name = ctk.CTkEntry(app,width=500)
student_name.pack(pady=10)

# -------------------------
# Department
# -------------------------

ctk.CTkLabel(app,text="Department").pack(anchor="w",padx=40)

department = ctk.CTkEntry(app,width=500)
department.pack(pady=10)

# -------------------------
# Year
# -------------------------

ctk.CTkLabel(app,text="Year").pack(anchor="w",padx=40)

year = ctk.CTkEntry(app,width=500)
year.pack(pady=10)

# -------------------------
# Section
# -------------------------

ctk.CTkLabel(app,text="Section").pack(anchor="w",padx=40)

section = ctk.CTkEntry(app,width=500)
section.pack(pady=10)

# -------------------------
# Phone
# -------------------------

ctk.CTkLabel(app,text="Phone").pack(anchor="w",padx=40)

phone = ctk.CTkEntry(app,width=500)
phone.pack(pady=10)

# -------------------------
# Email
# -------------------------

ctk.CTkLabel(app,text="Email").pack(anchor="w",padx=40)

email = ctk.CTkEntry(app,width=500)
email.pack(pady=10)

# -------------------------
# Capture Button
# -------------------------

capture = ctk.CTkButton(
    app,
    text="Capture Face",
    width=250,
    height=45
)

capture.pack(pady=30)

app.mainloop()