students = []

def add_student():
    name = input("Enter name: ")
    age = input("Enter age: ")
    course = input("Enter course: ")

    student = {
        "name": name,
        "age": age,
        "course": course
    }

    students.append(student)
    print("Student Added Successfully")


def view_students():
    if not students:
        print("No students found")
    else:
        for i, student in enumerate(students, start=1):
            print(f"\nStudent {i}")
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])


def search_student():
    name = input("Enter student name to search: ")

    for student in students:
        if student["name"].lower() == name.lower():
            print(student)
            return

    print("Student not found")


def delete_student():
    name = input("Enter student name to delete: ")

    for student in students:
        if student["name"].lower() == name.lower():
            students.remove(student)
            print("Student deleted")
            return

    print("Student not found")


def update_student():
    name = input("Enter student name to update: ")

    for student in students:
        if student["name"].lower() == name.lower():
            student["age"] = input("Enter new age: ")
            student["course"] = input("Enter new course: ")
            print("Student updated")
            return

    print("Student not found")


while True:
    print("\n--- STUDENT MANAGEMENT SYSTEM ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Update Student")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        update_student()

    elif choice == "6":
        print("Thank You")
        break

    else:
        print("Invalid choice")