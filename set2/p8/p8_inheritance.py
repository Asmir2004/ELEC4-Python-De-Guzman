# NAME: YASMIEN GUILLERMO DE GUZMAN
# SECTION: IV-BSIT-B
# ACTIVITY: P8 - Inheritance and Polymorphism
# DATE: DECEMBER 5, 2026

# I created a Person class as the parent class for the common attributes
class Person:

# I used __init__ func to set the name and age of a person
    def __init__(self, name, age):
        self.name = name
        self.age = age

# I used introduce func to print the introduction of a person
    def introduce(self):
        print("Hello, my name is " + self.name + " and I am " + str(self.age) + " years old")


# I created a Student class that inherits from person
class Student(Person):

# I added a course_section as the own attribute of student
    def __init__(self, name, age, course_section):
# I used super().__init__() to call the __init__ of Person so name and age are set by the parent
        super().__init__(name, age)
        self.course_section = course_section

# I used introduce to override so Student has a different output.
    def introduce(self):
        print("Hi, I am " + self.name + ", " + str(self.age) + " years old, from " + self.course_section)


# I created a Teacher class that also inherits from person
class Teacher(Person):
# I added subject as the own attribute of Teacher
    def __init__(self, name, age, subject):
# I used super().__init__() again to set name and age from  the parent
        super().__init__(name, age)
        self.subject = subject

# I used introduce to override so Teacher has a different output.
    def introduce(self):
        print("Hi, I am " + self.name + ", " + str(self.age) + " years old, and I teach " + self.subject)

persons = [Person("Yazzie Guillermo", 21), Student("Yasmien De Guzman", 22, "IV-BSIT-B"), Teacher("Carl Ferrer", 30, "Python Programming")]
for person in persons:
    person.introduce()



# In my program I used the Person class to share the name and age properties with Student and Teacher.
# I used super().__init__(name, age) to get the name and age from the Person class.
# I added course_section for Student and subject for Teacher.
# I changed the introduce() method in both classes to give different introductions between Student and Teacher.
# I put both object in one list and used a loop to call their introduce() method. This shows the same method works differently depending on the object.