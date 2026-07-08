import csv
import os
from datetime import datetime

# Attendance file path
attendance_folder = "attendance"
attendance_file = os.path.join(attendance_folder, "Attendance.csv")

# Create attendance folder if it doesn't exist
os.makedirs(attendance_folder, exist_ok=True)


def mark_attendance(name):
    today = datetime.now().strftime("%d-%m-%Y")
    current_time = datetime.now().strftime("%H:%M:%S")

    attendance_exists = os.path.exists(attendance_file)

    # Create CSV file with header if it doesn't exist
    if not attendance_exists:
        with open(attendance_file, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Name", "Date", "Time"])

    # Check for duplicate attendance
    already_marked = False

    with open(attendance_file, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row in reader:
            if len(row) >= 2:
                if row[0] == name and row[1] == today:
                    already_marked = True
                    break

    # Write attendance if not already marked
    if not already_marked:
        with open(attendance_file, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name, today, current_time])

        print(f"Attendance Marked: {name}")

    else:
        print(f"{name} is already marked today.")