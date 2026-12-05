# Person, Teacher and Student

# Create a parent class Person with name and age.
# Create a child class Student with roll number and marks.
# Create a child class Teacher with subject and salary.
# Requirements:
#     Use inheritance.
#     Initialize parent attributes using super().
#     Display all details.


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, roll, name, age, marks):
        self.rollNo = roll
        self.marks = marks
        super().__init__(name, age)

    def displayDetails(self):
        print("Student Details...")
        print(f"Roll No.: {self.rollNo}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Marks: {self.marks}")

class Teacher(Person):
    def __init__(self, name, age, subject, salary):
        self.subject = subject
        self.salary = salary
        super().__init__(name, age)

    def displayDetails(self):
        print("Teacher Details...")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Subject: {self.subject}")
        print(f"Salary: {self.salary}")

s = Student(1, "Aswin", 21, 80)
t = Teacher("Appu", 28, "Programming in Python", 50000)
s.displayDetails()
t.displayDetails()