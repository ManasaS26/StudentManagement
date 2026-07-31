students = []

def add_student(name, age):
    students.append({"name": name, "age": age})

def view_students():
    if not students:
        print("No students found.")
    else:
        for student in students:
            print(student)

def search_student(name):
    for student in students:
        if student["name"].lower() == name.lower():
            return student
    return None

def delete_student(name):
    for student in students:
        if student["name"].lower() == name.lower():
            students.remove(student)
            return True
    return False