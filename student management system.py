students = []

def add_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")

    student = {
        "ID": student_id,
        "Name": name,
        "Marks": marks
    }

    students.append(student)
    print("Student Added Successfully!\n")

def view_students():
    if not students:
        print("No student records found.\n")
        return

    for student in students:
        print(student)
    print()

def search_student():
    student_id = input("Enter Student ID to search: ")
    for student in students:
        if student["ID"] == student_id:
            print("Student Found:", student)
            return
    print("Student not found.\n")

def delete_student():
    student_id = input("Enter Student ID to delete: ")
    for student in students:
        if student["ID"] == student_id:
            students.remove(student)
            print("Student Deleted Successfully!\n")
            return
    print("Student not found.\n")

while True:
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Exiting Program...")
        break
    else:
        print("Invalid Choice. Try Again.\n")
