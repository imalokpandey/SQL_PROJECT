-- Create Database
CREATE DATABASE student_result_management;
USE student_result_management;

-- Create Students Table
CREATE TABLE Students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15),
    address VARCHAR(255)
);

-- Create Courses Table
CREATE TABLE Courses (
    course_id INT AUTO_INCREMENT PRIMARY KEY,
    course_name VARCHAR(100) NOT NULL,
    credits INT NOT NULL
);

-- Create Results Table
CREATE TABLE Results (
    result_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT,
    course_id INT,
    marks_obtained DECIMAL(5,2),
    grade VARCHAR(2),
    FOREIGN KEY (student_id) REFERENCES Students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES Courses(course_id) ON DELETE CASCADE
);
-- Drop existing tables if they exist to avoid conflicts during re-execution
DROP TABLE IF EXISTS students;
DROP TABLE IF EXISTS courses;
DROP TABLE IF EXISTS results;

-- Create Students table
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    phone TEXT NOT NULL,
    address TEXT
);

-- Create Courses table
CREATE TABLE courses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_name TEXT NOT NULL UNIQUE,
    credits INTEGER NOT NULL CHECK(credits > 0)
);

-- Create Results table
CREATE TABLE results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    course_id INTEGER,
    marks_obtained REAL NOT NULL CHECK(marks_obtained >= 0),
    grade TEXT NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE
);

-- Insert some initial dummy data for testing

-- Insert students
INSERT INTO students (first_name, last_name, email, phone, address) VALUES 
('John', 'Doe', 'john@example.com', '1234567890', '123 Main St'),
('Jane', 'Smith', 'jane@example.com', '9876543210', '456 Oak St'),
('Alice', 'Johnson', 'alice@example.com', '5551234567', '789 Pine St');

-- Insert courses
INSERT INTO courses (course_name, credits) VALUES 
('Mathematics', 3),
('Physics', 4),
('Computer Science', 5);

-- Insert results
INSERT INTO results (student_id, course_id, marks_obtained, grade) VALUES
(1, 1, 88.5, 'A'),
(2, 2, 75.0, 'B'),
(3, 3, 92.3, 'A+'),
(1, 3, 85.0, 'B+'),
(2, 1, 65.0, 'C');
