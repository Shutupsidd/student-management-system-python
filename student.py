from database import Database
from mysql.connector import Error

class Student:
    def __init__(self, name="", email="", course=""):
        self.name = name
        self.email = email
        self.course = course
        self.db = Database()

    def add_student(self):
        conn = self.db.connect()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO students (name, email, course) VALUES (%s, %s, %s)",
                (self.name, self.email, self.course)
            )
            conn.commit()
            print("✅ Student added successfully.")
        except Error as e:
            print("❌ Error:", e.msg)
        finally:
            conn.close()

    @staticmethod
    def view_students():
        db = Database()
        conn = db.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM students")
        students = cursor.fetchall()
        conn.close()

        if not students:
            print("📭 No students found.")
            return

        print("\nID | Name | Email | Course")
        print("-" * 50)
        for s in students:
            print(f"{s[0]} | {s[1]} | {s[2]} | {s[3]}")

    @staticmethod
    def update_student(student_id, name, email, course):
        db = Database()
        conn = db.connect()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE students
            SET name=%s, email=%s, course=%s
            WHERE id=%s
        """, (name, email, course, student_id))
        conn.commit()
        conn.close()
        print("✏️ Student updated successfully.")

    @staticmethod
    def delete_student(student_id):
        db = Database()
        conn = db.connect()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM students WHERE id=%s", (student_id,))
        conn.commit()
        conn.close()
        print("🗑️ Student deleted successfully.")
