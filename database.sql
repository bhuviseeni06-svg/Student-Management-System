CREATE DATABASE student_management;

USE student_management;

CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    department VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15) NOT NULL
);

INSERT INTO students (name, age, department, email, phone)
VALUES
('John Doe', 20, 'Computer Science', 'john@example.com', '9876543210'),
('Alice Smith', 21, 'Information Technology', 'alice@example.com', '9876543211');