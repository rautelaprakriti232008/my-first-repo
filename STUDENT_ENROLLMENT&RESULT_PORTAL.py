#Prakriti Rautela
#Enrollment No. - 2502140057
#Student Enrollment & Result Portal
PASSWORD = "admin123"
students = []
student_ids = set()
courses = [
    ("CSE101", "Introduction to Computing", 3),
    ("MTH101", "Mathematics I", 4),
    ("ENG101", "English Communication", 2)
]
results = {}
def login():
    while True:
        print("----WELCOME TO STUDENT ENROLLMENT & RESULT PORTAL------")
        pwd = input("Enter password to access portal: ")
        if pwd == PASSWORD:
            print("Access granted.\n")
            break
        else:
            print("Incorrect password! Try again.\n")


def find_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def add_student():
    print("\n--- Enroll New Student ---")
    student_id = input("Enter Student ID: ")

    if student_id in student_ids:
        print("Student ID already exists!\n")
        return

    name = input("Enter Name: ")
    course = input("Enter Course: ")
    contact = input("Enter Contact Info: ")

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "contact": contact
    }

    students.append(student)
    student_ids.add(student_id)
    print("Student enrolled successfully!\n")

def view_students():
    print("\n--- Student List ---")
    if not students:
        print("No students enrolled yet.\n")
        return

    for student in students:
        print(f"ID: {student['id']} | Name: {student['name']} | Course: {student['course']} | Contact: {student['contact']}")
    print()

def modify_student_info():
    print("\n--- Modify Student Information ---")
    student_id = input("Enter Student ID to modify: ")
    student = find_student(student_id)

    if not student:
        print("Student not found!\n")
        return

    print("Leave field blank to keep existing value.")
    name = input(f"New Name [{student['name']}]: ") or student['name']
    course = input(f"New Course [{student['course']}]: ") or student['course']
    contact = input(f"New Contact [{student['contact']}]: ") or student['contact']

    student.update({"name": name, "course": course, "contact": contact})
    print("Student information updated!\n")

def delete_student():
    print("\n--- Delete Student ---")
    student_id = input("Enter Student ID to delete: ")
    student = find_student(student_id)

    if not student:
        print("Student not found!\n")
        return

    students.remove(student)
    student_ids.remove(student_id)
    if student_id in results:
        del results[student_id]
    print(" Student record deleted successfully!\n")


def manage_results():
    print("\n--- Manage Student Results ---")
    student_id = input("Enter Student ID: ")

    if student_id not in student_ids:
        print("Student ID not found! Please enroll first.\n")
        return

    print("\nAvailable Courses:")
    for code, name, credits in courses:
        print(f"{code} - {name} ({credits} Credits)")

    while True:
        course_code = input("\nEnter Course Code to add grade (or 'done' to finish): ").upper()
        if course_code == "DONE":
            break

        valid_codes = [c[0] for c in courses]
        if course_code not in valid_codes:
            print("Invalid course code!")
            continue

        grade = input("Enter Grade (A/B/C/D/F): ").upper()
        if student_id not in results:
            results[student_id] = {}
        results[student_id][course_code] = grade
        print("Grade added/updated.")


def generate_reports():
    print("\n--- Reports Menu ---")
    print("1. View Student Grade Report")
    print("2. View Enrollment Statistics")
    print("3. Calculate Average Grade (Simple)")
    choice = input("Enter choice: ")

    if choice == "1":
        student_id = input("Enter Student ID: ")
        if student_id not in results:
            print("No grades found for this student.\n")
            return

        print(f"\nGrade Report for {student_id}:")
        for course_code, grade in results[student_id].items():
            print(f"{course_code}: {grade}")
        print()

    elif choice == "2":
        print("\n--- Enrollment Statistics ---")
        print(f"Total Students Enrolled: {len(students)}")
        course_counts = {}
        for s in students:
            course_counts[s["course"]] = course_counts.get(s["course"], 0) + 1
        for course, count in course_counts.items():
            print(f"{course}: {count} student(s)")
        print()

    elif choice == "3":
        student_id = input("Enter Student ID: ")
        if student_id not in results or not results[student_id]:
            print(" No grades available.\n")
            return

        grade_points = {'A': 4, 'B': 3, 'C': 2, 'D': 1, 'F': 0}
        grades = results[student_id].values()
        avg = sum(grade_points.get(g, 0) for g in grades) / len(grades)
        print(f"Average Grade Point: {avg:.2f}\n")

    else:
        print("Invalid option!\n")

def search_student():
    print("\n--- Search Students ---")
    print("1. By ID\n2. By Name\n3. By Course")
    choice = input("Enter choice: ")

    if choice == "1":
        sid = input("Enter Student ID: ")
        student = find_student(sid)
        if student:
            print(student)
        else:
            print(" Not found!")
    elif choice == "2":
        name = input("Enter name: ").lower()
        found = [s for s in students if name in s["name"].lower()]
        for s in found:
            print(s)
        if not found:
            print("Not found!")
    elif choice == "3":
        course = input("Enter course: ").lower()
        found = [s for s in students if course in s["course"].lower()]
        for s in found:
            print(s)
        if not found:
            print(" Not found!")
    print()

def main_menu():
    while True:
        print("======== Student Enrollment & Result Portal ========")
        print("1. Enroll Student")
        print("2. Modify Student Info")
        print("3. Delete Student")
        print("4. View All Students")
        print("5. Manage Results")
        print("6. Reports")
        print("7. Search")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            modify_student_info()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            view_students()
        elif choice == "5":
            manage_results()
        elif choice == "6":
            generate_reports()
        elif choice == "7":
            search_student()
        elif choice == "8":
            print("Exiting the portal. Goodbye!")
            break
        else:
            print("Invalid choice! Try again.\n")

if __name__ == "__main__":
    login()
    main_menu()
