from student import Student
from database import load_students, save_students


def read_student(sid):
    name = input("Name: ").strip()
    age = int(input("Age: "))
    dept = input("Department: ").strip()

    return Student(sid, name, age, dept)


def add_student(students):
    sid = input("ID: ").strip()

    if sid in students:
        print("ID already exists")
        return

    students[sid] = read_student(sid)
    save_students(students)
    print("Added")


def view_all(students):
    if not students:
        print("No students")

    for student in list(students.values()):
        student.display()


def search_student(students):
    sid = input("ID: ").strip()
    student = students.get(sid)

    if student is None:
        print("Not found")
    else:
        student.display()


def update_student(students):
    sid = input("ID: ").strip()

    if sid not in students:
        print("Not found")
        return

    students[sid] = read_student(sid)
    save_students(students)
    print("Updated")


def delete_student(students):
    sid = input("ID: ").strip()

    if sid not in students:
        print("Not found")
        return

    del students[sid]
    save_students(students)
    print("Deleted")


def main():
    try:
        students = load_students()

    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        print("Cannot read student file. Check before editing.")
        return

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                add_student(students)

            elif choice == "2":
                view_all(students)

            elif choice == "3":
                search_student(students)

            elif choice == "4":
                update_student(students)

            elif choice == "5":
                delete_student(students)

            elif choice == "6":
                print("Goodbye!")
                break

            else:
                print("Invalid choice. Try again.")

        except ValueError as error:
            print("Invalid input:", error)

        except OSError:
            print("Could not save data. Check the file path.")


if __name__ == "__main__":
    main()
