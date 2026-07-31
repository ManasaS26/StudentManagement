def save_students(students):
    with open("students.txt", "w") as file:
        for student in students:
            file.write(f"{student['name']},{student['age']}\n")