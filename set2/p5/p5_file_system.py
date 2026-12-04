# NAME: YASMIEN GUILLERMO DE GUZMAN
# SECTION: IV-BSIT-B
# ACTIVITY: P5 - STUDENT INFORMATION FILE SYSTEM
# DATE: DECEMBER 4, 2026

# I used students = [] to store student records
students = []

# I used students.txt for the text file name
FILE_NAME = "students.txt"

# I created a load_students function to load existing student records
def load_students():

# I used try to try if the code is working
    try: 
# open file with read mode
        with open(FILE_NAME, "r") as file:
            for line in file:
                record = line.strip().split(",")

                if len(record) == 4:
                    students.append(record)
                
# except to prevent the program from stopping when it encounters a problem
    except FileNotFoundError:
        print("No existing student records found.")

# I created a save_students function to save student records
def save_students():
# open file with write mode
    with open(FILE_NAME, "w") as file:
        for student in students:
            file.write(",".join(student) + "\n")

# I created an add_students function to add new student records.
def add_students():
    student_id = input("Enter Student ID: ")
    full_name = input("Enter Full Name: ")
    course_section = input("Enter Course/Section: ")

    try:
        general_ave = float(input("Enter General Average: "))
        student = [
            student_id,
            full_name,
            course_section,
            str(general_ave)
        ]

        students.append(student)
        save_students()

        print("Student record added successfully!")

    except ValueError:
        print("Invalid input! Please enter a valid number for the average.")


# I created a display_students function to display all student records.
def display_students():
    if len(students) == 0:
        print("No student record found.")
    else:
        print("\n===== STUDENTS RECORDS =====")

        for student in students:
            print("\nStudent ID: ", student[0])
            print("Full Name: ", student[1])
            print("Course/Section: ", student[2])
            print("General Average: ", student[3])


# I created a search_student function to search a student records using Student ID
def search_student():
    student_id = input("Enter Student ID you want to search: ")

    found = False

    for student in students:
        if student[0] == student_id:
            print("\nStudent ID: ", student[0])
            print("Full Name: ", student[1])
            print("Course/Section: ", student[2])
            print("General Average: ", student[3])

            found = True
            break
    if found == False:
        print("Student record not found.")


# I created a update_student function to update student information
def update_student():
    student_id = input("Enter Student ID to update: ")

    found = False

    for student in students:
        if student[0] == student_id:
            found = True
            print("\n===== UPDATE STUDENT INFORMATION =====")

            new_name = input("Enter New Full Name: ")
            new_course_section = input("Enter New Course/Section: ")

            try:
                new_ave = float(input("Enter New General Average: "))

                student[1] = new_name
                student[2] = new_course_section
                student[3] = str(new_ave)

                save_students()

                print("Student record updated successfully!")

            except ValueError:
                print("Invalid input! Please enter a valid number for the average.")
            
            break
        

    if found == False:
        print("Student record not found.")


# I create main function that combine all the func I created.
def main():
    load_students()

    while True:
        print("\n===== STUDENT INFORMATION SYSTEM =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_students()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            print("Thank you for using Student File System!")
            break
        else:
            print("Invalid choice! Please try again.")

main()       