## properties of OOP

'''
1. Inheritance
2. Polymorphism
3. Encapsulation
4. Abstraction
'''

# Inheritance

#Single Inheritance
class Animal:
    def eat(self):
        print("Animal is Eating...")

class Dog(Animal):
    def bark(self):
        print("Dog is Barking...")

a = Animal()
# a.eat()
d = Dog()
# d.bark()
# d.eat()

# Multiple Inheritance
class Father:
    def call(self):
        print("Father Class")

class Mother:
    def tell(self):
        print("Mother Class")

class Child(Father, Mother):
    pass

c = Child()
# c.tell()
# c.call()

# Multi Level Inheritance
class GrandFather:
    def tell(self):
        print("Grand Father's Properties")

class Father(GrandFather):
    def call(self):
        print("Father's Properties")

class Child(Father):
    pass

ch = Child()
# ch.tell()
# ch.call()

# Hierarchical Inheriance
class A:
    def show(self):
        print("Class A")

class B(A):
    def display(self):
        print("Class B")

class C(A):
    def display(self):
        print("Class C")
b = B()
c = C()
# b.display()
# c.display()
# b.show()
# c.show()

# Hybrid Inheritance
class A:
    def display(self):
        print("Class A")

class B(A):
    def show(self):
        print("Class B")

class C(A):
    def printer(self):
        print("Class C")

class D(B, C):
    pass

# super()
class Academics:
    def __init__(self, marks):
        self.marks = marks
        print("Academic Details Initialized Successfully")

class Student(Academics):
    def __init__(self, name, dept, div, marks):
        self.name = name
        self.dept = dept
        self.div = div
        super().__init__(marks)
        print("Object for Student Class initialized Successfully")

    def display(self):
        print(f"Name: {self.name}")
        print(f"Department: {self.dept}")
        print(f"Division: {self.div}")
        print(f"Marks: {self.marks}")

# s1 = Student("Aswin", "CSE", "A", 70)
# s1.display()

# Polymorphism

# class Dog:
#     def sound(self):
#         print("Bark...")

# class Cat:
#     def sound(self):
#         print("Meow...")

# Method Overriding
class Animal:
    def sound(self):
        print("Animal's Sound")

class Dog(Animal):
    def sound(self):
        print(f"Dog is Barking...")

a = Animal()
# a.sound()
d = Dog()
# d.sound()

# Encapsulation
class Student:
    def __init__(self, name, age, marks):
        self.name = name        # Public Attribute
        self._age = age         # Protected Attribute
        self.__marks = marks    # Private Attribute

    def displayMark(self):
        return self.__marks

    def setMark(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            raise ValueError

s = Student("Aswin", 21, 80)
# print(s.name)
# print(s._age)
# print(s.displayMark())
# s.setMark(95)
# print(s.displayMark())

# Abstraction
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Square(Shape):
    def __init__(self, l):
        self.l = l

    def area(self):
        return self.l ** 2


s = Square(10)
print(s.area())