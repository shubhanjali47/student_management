students = {}

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        roll_no = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        marks = input("Enter Marks: ")

        students[roll_no] = {
            "Name": name,
            "Marks": marks
        }

        print("Student added successfully!")

    elif choice == "2":
        print("Choice 2 selected")
        if not students:
            print("No students found!")
        else:
            print("\nStudent Records:")
            for roll_no, details in students.items():
                print(f"\nRoll No: {roll_no}")
                print(f"Name: {details['Name']}")
                print(f"Marks: {details['Marks']}")

    elif choice == "3":
        roll_no = input("Enter Roll Number to search: ")

        if roll_no in students:
            print("\nStudent Found:")
            print(f"Name: {students[roll_no]['Name']}")
            print(f"Marks: {students[roll_no]['Marks']}")
        else:
            print("Student not found!")

    elif choice == "4":
        roll_no = input("Enter Roll Number to update: ")

        if roll_no in students:
            print("\nCurrent Details:")
            print(f"Name: {students[roll_no]['Name']}")
            print(f"Marks: {students[roll_no]['Marks']}")

            name = input("Enter New Name: ")
            marks = input("Enter New Marks: ")

            students[roll_no] = {
                "Name": name,
                "Marks": marks
            }

            print("Student updated successfully!")
        else:
            print("Student not found!")

    elif choice == "5":
        roll_no = input("Enter Roll Number to delete: ")

        if roll_no in students:
            del students[roll_no]
            print("Student deleted successfully!")
        else:
            print("Student not found!")

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")