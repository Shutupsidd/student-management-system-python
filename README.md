🎓 Student Management System (Python + MySQL)

A console-based Student Management System built using Python, Object-Oriented Programming, and MySQL, demonstrating real-world CRUD operations and clean backend architecture.

🚀 Features

Add new students

View all students

Update student details

Delete students

MySQL database integration

OOP-based design

SQL injection–safe queries

Error handling and input validation

🛠️ Technologies Used

Python 3

MySQL

mysql-connector-python

SQL

Object-Oriented Programming (OOP)

📂 Project Structure
student-management-system-python/
│
├── main.py          # Application entry point
├── database.py      # Database connection logic
├── student.py       # Student model (CRUD operations)
├── config.py        # Database configuration
├── requirements.txt # Project dependencies
└── README.md

⚙️ Setup Instructions
1️⃣ Clone the Repository
git clone https://github.com/your-username/student-management-system-python.git
cd student-management-system-python

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Create MySQL Database
CREATE DATABASE student_management;

4️⃣ Configure Database

Edit config.py:

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "your_password",
    "database": "student_management"
}

5️⃣ Run the Application
python main.py

📸 Sample Output
===== Student Management System =====
1. Add Student
2. View Students
3. Update Student
4. Delete Student
5. Exit

🧠 Concepts Demonstrated

Object-Oriented Programming (Encapsulation, Separation of Concerns)

SQL CRUD operations

Database schema design

Parameterized queries (SQL Injection prevention)

Modular Python architecture

📈 Future Improvements

Flask web interface

User authentication

REST API

Pagination & search

Docker support

👤 Author

Siddharth Jha
Python Developer

