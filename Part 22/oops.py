class ClassName:
    # properties
    # actions
    pass

class Student:
    clgName = "CCEA"

    def __init__(self, name, dept, div, marks, clg="CCEA"):
        self.name = name
        self.dept = dept
        self.div = div
        self.marks = marks
        self.clgName = clg
        print("Object for Student Class initialized Successfully")

    def display(self):
        print(f"College: {self.clgName}")
        print(f"Name: {self.name}")
        print(f"Department: {self.dept}")
        print(f"Division: {self.div}")
        print(f"Marks: {self.marks}")

    @classmethod
    def showCollege(cls):
        print(cls.clgName)

    @staticmethod
    def add(a, b):
        return a+b





s1 = Student("Aswin", "CSE", "A", 70, "CAPE College of Engineering Alappuzha")
# s1.name = "Aswin"
# s1.age = 21
# print(s1.name)

s1.display()

s1.showCollege()

print(s1.add(10, 20))