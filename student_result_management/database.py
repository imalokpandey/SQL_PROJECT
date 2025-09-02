import sqlite3

# Function to create and return a database connection
def create_connection():
    conn = sqlite3.connect("student_management.db")
    return conn

# Function to create the 'students' table
def create_table():
    conn = create_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        phone TEXT NOT NULL,
        address TEXT
    )
    ''')
    
    conn.commit()
    conn.close()

# Function to insert a student into the database
def add_student(first_name, last_name, email, phone, address):
    conn = create_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
    INSERT INTO students (first_name, last_name, email, phone, address)
    VALUES (?, ?, ?, ?, ?)
    ''', (first_name, last_name, email, phone, address))
    
    conn.commit()
    conn.close()

# Function to fetch all students from the database
def view_students():
    conn = create_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    
    conn.close()
    return rows

# Function to update student details in the database
def update_student(student_id, first_name, last_name, email, phone, address):
    conn = create_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
    UPDATE students
    SET first_name = ?, last_name = ?, email = ?, phone = ?, address = ?
    WHERE id = ?
    ''', (first_name, last_name, email, phone, address, student_id))
    
    conn.commit()
    conn.close()

# Function to delete a student from the database
def delete_student(student_id):
    conn = create_connection()
    cursor = conn.cursor()
    
    cursor.execute('DELETE FROM students WHERE id = ?', (student_id,))
    
    conn.commit()
    conn.close()

