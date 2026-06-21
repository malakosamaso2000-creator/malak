class Student:
    def __init__(self, name, age, student_id):
        self.name = name
        self.age = age
        self.student_id = student_id
        self.subjects = []

    def add_subject(self, subject):
        self.subjects.append(subject)

    def show_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"ID: {self.student_id}")

class Teacher:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject

    def teach(self):
        print(f"{self.name} is teaching {self.subject}")

class Subject:
    def __init__(self, name, code):
        self.name = name
        self.code = code

class ClassRoom:
    def __init__(self, class_name):
        self.class_name = class_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def show_students(self):
        print(f"Class {self.class_name} Students:")
        for s in self.students:
            print(s.name)

class School:
    def __init__(self, name):
        self.name = name
        self.classes = []

    def add_class(self, classroom):
        self.classes.append(classroom)

    def show_school(self):
        print(f"School Name: {self.name}")
        for c in self.classes:
            print(c.class_name)

# === Main ===
math = Subject("Math", "M101")

s1 = Student("Ahmed", 15, 1)
s2 = Student("Sara", 14, 2)  

t1 = Teacher("Mr. Ali", "Math")

class1 = ClassRoom("1A")
class1.add_student(s1)
class1.add_student(s2)

school = School("Future School")
school.add_class(class1)

school.show_school()
class1.show_students()
