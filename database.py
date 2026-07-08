import sqlite3

# Connect to database
conn = sqlite3.connect("attendance.db")

cursor = conn.cursor()

# Create Student Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT,
    year TEXT,
    section TEXT,
    phone TEXT,
    email TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully!")