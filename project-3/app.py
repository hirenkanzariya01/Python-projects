students = []


def add_student():
    print("\n--- Add New Student ---")
    student_id = input("Enter Student ID: ")
    for student in students:
        if student["identity"][0] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    grade = input("Enter Student Grade (A, A+, B, B+...): ")
    dob = input("Enter Date of Birth (YYYY-MM-DD): ")
    subject_input = input("Enter Subjects (comma separated): ")

    subjects = {s.strip() for s in subject_input.split(",")}
    identity = (student_id, dob)

    students.append(
        {
            "identity": identity,
            "name": name,
            "age": age,
            "grade": grade,
            "subjects": subjects,
        }
    )
    print("---->", students)
    print("Student added successfully!")


def display_students():
    print("\n--- All Student Records ---")

    for student in students:
        print("\n--------------------------------")
        print("Student ID :", student["identity"][0])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Grade:", student["grade"])
        print("DOB:", student["identity"][1])
        print("Subjects:", ", ".join(sorted(student["subjects"])))
        print("--------------------------------")


def update_student():
    print("\n--- Update Student Information ---")
    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["identity"][0] == student_id:
            print("1. Update Age.")
            print("2. Update Grade.")
            print("3. Update Subjects.")
            choice = input("Select what you want to update :- ")

            if choice == "1":
                new_age = int(input("Enter New Age: "))
                student["age"] = new_age
                print("Age updated successfully.")
            elif choice == "2":
                student["grade"] = input("Enter New Grade: ")
                print("Grade updated successfully.")
            elif choice == "3":
                subject_input = input("Enter New Subjects: ")
                student["subjects"] = {s.strip() for s in subject_input.split(",")}
                print("Subjects updated successfully ")
            else:
                print("Invalid Option ")
            return

    print("Student not found!")


def delete_student():
    print("\n----- Delete Student -----")
    student_id = input("Enter Student ID to delete:- ")

    for student in students:
        if student["identity"][0] == student_id:
            students.remove(student)
            print("Student deleted successfully ")
            return

    print("Student not found!")


def display_subjects():
    print("\n--- Subjects Offered ---")
    all_subjects = set()
    for student in students:
        all_subjects.update(student["subjects"])

    if not all_subjects:
        print("No subjects available.")
    else:
        print("Available Subjects:")
        for subject in all_subjects:
            print(subject)


print("STUDENT DATA ORGANIZER")

while True:
    print("\n========== MAIN MENU ==========")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Update Student Information")
    print("4. Delete Student")
    print("5. Display Subjects Offered")
    print("6. Exit")

    choice = input("\nEnter Your Choice:- ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        display_subjects()
    elif choice == "6":
        print("Thank you for using Student Data Organizer")
        break
    else:
        print("Invalid choice! Please select between 1 and 6.")
