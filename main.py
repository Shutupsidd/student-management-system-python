from database import Database
from student import Student

def menu():
    print("\n===== Student Management System (MySQL) =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

def main():
    Database().create_table()

    while True:
        menu()
        choice = input("Enter choice (1-5): ")

        if choice == "1":
            name = input("Name: ").strip()
            email = input("Email: ").strip()
            course = input("Course: ").strip()

            if not name or not email or not course:
                print("❌ All fields required.")
                continue

            Student(name, email, course).add_student()

        elif choice == "2":
            Student.view_students()

        elif choice == "3":
            try:
                sid = int(input("Student ID: "))
                name = input("New Name: ")
                email = input("New Email: ")
                course = input("New Course: ")
                Student.update_student(sid, name, email, course)
            except ValueError:
                print("❌ Invalid input.")

        elif choice == "4":
            try:
                sid = int(input("Student ID: "))
                Student.delete_student(sid)
            except ValueError:
                print("❌ Invalid ID.")

        elif choice == "5":
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice.")

if __name__ == "__main__":
    main()
