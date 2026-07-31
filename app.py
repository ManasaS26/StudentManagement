from database import *
from file_handler import save_students

while True:

    print("\nStudent Management System")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Save")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Name: ")
        age = input("Age: ")

        try:
            age = int(age)
            add_student(name, age)
            print("Student Added")
        except ValueError:
            print("Age must be a number")

    elif choice == "2":
        view_students()

    elif choice == "3":
        name = input("Enter name: ")
        student = search_student(name)

        if student:
            print(student)
        else:
            print("Student not found")

    elif choice == "4":
        name = input("Enter name: ")

        if delete_student(name):
            print("Deleted Successfully")
        else:
            print("Student not found")

    elif choice == "5":
        save_students(students)
        print("Saved")

    elif choice == "6":
        print("Thank you")
        break

    else:
        print("Invalid Choice")