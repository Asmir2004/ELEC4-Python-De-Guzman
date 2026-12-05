# NAME: YASMIEN GUILLERMO DE GUZMAN
# SECTION: IV-BSIT-B
# ACTIVITY: P7 - Student Management System with Classes
# DATE: DECEMBER 5, 2026


# I created a Subject class to store the details of a subject
class Subject:
# I used __init__ func in Subject to set the code and title when a Subject object is created
    def __init__(self, code, title):
        self.code = code
        self.title = title

# I created a display_details func to print the subject code and title
    def display_details(self):
        print(self.code + " - " + self.title)


# I created a Student class to store the information of a student
class Student:
# I used __init__ func in Student to set the student id and name when a Student object is created
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
# I used 2 underscore (__) to make the grade private, so it cannot be changed directly outside the class
        self.__grade = 0 

# I created a get_grade func to read the private grade
    def get_grade(self):
        return self.__grade

# I created set_grade to change the private grade
    def set_grade(self, new_grade):
        if new_grade >= 0 and new_grade <= 100:
            self.__grade = new_grade
        else:
            print("Invalid grade: " + str(new_grade) + ". The grade must be from 0 to 100.")

# I created update_name func to change the name of the student
    def update_name(self, new_name):
        self.name = new_name

# I created a display_details func to display the student_id, name,  and __grade
    def display_details(self):
        print(self.student_id + " | " + self.name + " | Grade " + str(self.__grade))


# I created a Section class that holds a subject and many students
class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

# I created a add_student func to add a Student object to the section
    def add_student(self, student):
        self.students.append(student)

# I created list_students func to display the section, subject , and all students
    def list_students(self):
        print("Section: " + self.section_name)
        self.subject.display_details()

        for student in self.students:
            student.display_details()


subject = Subject("ELEC 4", "Python Programming")
section = Section("IV-BSIT-B", subject)

student1 = Student("2024-0001", "Asmir Salon")
student2 = Student("2025-0002", "Yazzie Guillermo")
student3 = Student("2026-0003", "Yasmien De Guzman")

student1.set_grade(96)
student2.set_grade(97)
student3.set_grade(98)

section.add_student(student1)
section.add_student(student2)
section.add_student(student3)

print("===== BEFORE UPDATE =====")
section.list_students()

print("\n===== UPDATE =====")
student2.update_name("Mien Guillermo")
student2.set_grade(150)
student2.set_grade(99)
print("Mien's grade using the getter: " + str(student2.get_grade()))

print("\n===== AFTER UPDATE =====")
section.list_students()