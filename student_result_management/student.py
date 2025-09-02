from tkinter import *
from tkinter import messagebox, ttk
import database

# Function to open Add Student window
def open_add_student_window():
    window = Toplevel()
    window.title("Add Student")
    window.geometry("400x300")
    
    # Labels and entry boxes for student details
    Label(window, text="First Name:").grid(row=0, column=0)
    first_name_entry = Entry(window)
    first_name_entry.grid(row=0, column=1)

    Label(window, text="Last Name:").grid(row=1, column=0)
    last_name_entry = Entry(window)
    last_name_entry.grid(row=1, column=1)

    Label(window, text="Email:").grid(row=2, column=0)
    email_entry = Entry(window)
    email_entry.grid(row=2, column=1)

    Label(window, text="Phone:").grid(row=3, column=0)
    phone_entry = Entry(window)
    phone_entry.grid(row=3, column=1)

    Label(window, text="Address:").grid(row=4, column=0)
    address_entry = Entry(window)
    address_entry.grid(row=4, column=1)

    # Button to save student
    def save_student():
        first_name = first_name_entry.get()
        last_name = last_name_entry.get()
        email = email_entry.get()
        phone = phone_entry.get()
        address = address_entry.get()

        database.add_student(first_name, last_name, email, phone, address)
        messagebox.showinfo("Success", "Student added successfully")
        window.destroy()

    Button(window, text="Save", command=save_student).grid(row=5, column=1)

# Function to open View Students window
def open_view_students_window():
    window = Toplevel()
    window.title("View Students")
    window.geometry("700x400")

    students = database.view_students()

    tree = ttk.Treeview(window, columns=("ID", "First Name", "Last Name", "Email", "Phone", "Address"), show="headings")
    tree.heading("ID", text="ID")
    tree.heading("First Name", text="First Name")
    tree.heading("Last Name", text="Last Name")
    tree.heading("Email", text="Email")
    tree.heading("Phone", text="Phone")
    tree.heading("Address", text="Address")

    for student in students:
        tree.insert("", "end", values=student)

    tree.pack(fill="both", expand=True)

# Function to open Update Student window
def open_update_student_window():
    window = Toplevel()
    window.title("Update Student")
    window.geometry("400x400")

    Label(window, text="Enter Student ID:").grid(row=0, column=0)
    id_entry = Entry(window)
    id_entry.grid(row=0, column=1)

    def fetch_student():
        student_id = id_entry.get()
        students = database.view_students()
        student = [s for s in students if s[0] == int(student_id)]
        if not student:
            messagebox.showerror("Error", "Student not found!")
            return
        student = student[0]

        Label(window, text="First Name:").grid(row=1, column=0)
        first_name_entry = Entry(window)
        first_name_entry.grid(row=1, column=1)
        first_name_entry.insert(0, student[1])

        Label(window, text="Last Name:").grid(row=2, column=0)
        last_name_entry = Entry(window)
        last_name_entry.grid(row=2, column=1)
        last_name_entry.insert(0, student[2])

        Label(window, text="Email:").grid(row=3, column=0)
        email_entry = Entry(window)
        email_entry.grid(row=3, column=1)
        email_entry.insert(0, student[3])

        Label(window, text="Phone:").grid(row=4, column=0)
        phone_entry = Entry(window)
        phone_entry.grid(row=4, column=1)
        phone_entry.insert(0, student[4])

        Label(window, text="Address:").grid(row=5, column=0)
        address_entry = Entry(window)
        address_entry.grid(row=5, column=1)
        address_entry.insert(0, student[5])

        def save_changes():
            first_name = first_name_entry.get()
            last_name = last_name_entry.get()
            email = email_entry.get()
            phone = phone_entry.get()
            address = address_entry.get()

            database.update_student(student_id, first_name, last_name, email, phone, address)
            messagebox.showinfo("Success", "Student updated successfully")
            window.destroy()

        Button(window, text="Save Changes", command=save_changes).grid(row=6, column=1)

    Button(window, text="Fetch Details", command=fetch_student).grid(row=0, column=2)

# Function to open Delete Student window
def open_delete_student_window():
    window = Toplevel()
    window.title("Delete Student")
    window.geometry("300x200")

    Label(window, text="Enter Student ID:").grid(row=0, column=0)
    id_entry = Entry(window)
    id_entry.grid(row=0, column=1)

    def delete_student():
        student_id = id_entry.get()
        database.delete_student(student_id)
        messagebox.showinfo("Success", "Student deleted successfully")
        window.destroy()

    Button(window, text="Delete", command=delete_student).grid(row=1, column=1)

