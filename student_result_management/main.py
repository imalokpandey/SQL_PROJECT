from tkinter import *
import student
import database

# Create main application window
def main_app():
    window = Tk()
    window.title("Student Result Management System")
    window.geometry("600x400")

    # Create buttons for various student management functionalities
    Button(window, text="Add Student", width=20, command=student.open_add_student_window).pack(pady=10)
    Button(window, text="View Students", width=20, command=student.open_view_students_window).pack(pady=10)
    Button(window, text="Update Student", width=20, command=student.open_update_student_window).pack(pady=10)
    Button(window, text="Delete Student", width=20, command=student.open_delete_student_window).pack(pady=10)

    window.mainloop()

if __name__ == "__main__":
    database.create_table()  # Ensure the database table exists
    main_app()  # Start the GUI
