# 1. List of students with low attendance rates
low_attendance_students = ["Ali", "Omar", "Hassan"]

# 2. Function to check if a student is on the warning list
def check_student_status(name):
    if name in low_attendance_students:
        return f"⚠️ Warning: Student {name} has exceeded the maximum allowed absences!"
    else:
        return f"✅ Student {name} is safe with an excellent attendance record."

# 3. Executing the function and printing results
print(check_student_status("Ahmed"))
print(check_student_status("Omar"))