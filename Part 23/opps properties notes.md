# Python OOP – Four Major Principles (Cheat Sheet)

## 1. Introduction to the Four Principles of OOP

Object-Oriented Programming is based on four major principles:

1. **Inheritance** – Acquiring properties and methods from another class.
2. **Polymorphism** – One interface or method name can represent different behaviors.
3. **Encapsulation** – Combining data and methods inside a class and controlling access to internal data.
4. **Abstraction** – Hiding implementation details and showing only essential functionality.

These principles help create organized, reusable, maintainable, and flexible programs.

---

# 2. Inheritance

### What is Inheritance?

Inheritance is an OOP feature in which one class acquires the attributes and methods of another class.

It allows us to reuse existing code instead of writing the same code again.

### Important Terminology

- **Parent class / Base class / Superclass:** The class whose features are inherited.
- **Child class / Derived class / Subclass:** The class that inherits features from another class.

### Syntax

```python
class Parent:
    # Parent class properties
    pass

class Child(Parent):
    # Child class properties
    pass
```

### Example

```python
class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

d = Dog()

d.eat()
d.bark()
```

Output:

```text
Animal is eating
Dog is barking
```

Explanation:
- `Animal` is the parent class.
- `Dog` is the child class.
- `Dog` inherits the `eat()` method from `Animal`.
- The `Dog` class also has its own `bark()` method.

### Types of Inheritance

Python supports five commonly taught types of inheritance.

#### A. Single Inheritance

One child class inherits from one parent class.

```python
class Parent:
    def display(self):
        print("Parent class")

class Child(Parent):
    def show(self):
        print("Child class")

c = Child()
c.display()
c.show()
```

Output:

```text
Parent class
Child class
```

#### B. Multiple Inheritance

One child class inherits from more than one parent class.

```python
class Father:
    def father_method(self):
        print("Father's method")

class Mother:
    def mother_method(self):
        print("Mother's method")

class Child(Father, Mother):
    def child_method(self):
        print("Child's method")

c = Child()

c.father_method()
c.mother_method()
c.child_method()
```

Output:

```text
Father's method
Mother's method
Child's method
```

#### C. Multilevel Inheritance

A class inherits from another child class, forming a chain.

```python
class Grandfather:
    def show1(self):
        print("Grandfather")

class Father(Grandfather):
    def show2(self):
        print("Father")

class Son(Father):
    def show3(self):
        print("Son")

s = Son()

s.show1()
s.show2()
s.show3()
```

Output:

```text
Grandfather
Father
Son
```

#### D. Hierarchical Inheritance

Multiple child classes inherit from the same parent class.

```python
class Animal:
    def eat(self):
        print("Eating")

class Dog(Animal):
    def bark(self):
        print("Barking")

class Cat(Animal):
    def meow(self):
        print("Meowing")

d = Dog()
c = Cat()

d.eat()
d.bark()

c.eat()
c.meow()
```

Output:

```text
Eating
Barking
Eating
Meowing
```

#### E. Hybrid Inheritance

A combination of two or more types of inheritance.

```python
class A:
    def show(self):
        print("Class A")

class B(A):
    def display(self):
        print("Class B")

class C(A):
    def print_data(self):
        print("Class C")

class D(B, C):
    pass

d = D()
d.show()
d.display()
d.print_data()
```

Output:

```text
Class A
Class B
Class C
```

### The `super()` Function

The `super()` function is used to access methods from a parent class, commonly when extending a parent class's constructor or method.

Example:

```python
class Parent:
    def __init__(self):
        print("Parent constructor")

class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Child constructor")

c = Child()
```

Output:

```text
Parent constructor
Child constructor
```

Here, `super().__init__()` calls the parent class's initializer.

### Method Overriding

Method overriding occurs when a child class provides its own implementation of a method already defined in its parent class.

```python
class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

d = Dog()
d.sound()
```

Output:

```text
Dog barks
```

The child class's method is used instead of the inherited implementation.

### Method Resolution Order (MRO)

MRO determines the order in which Python searches for methods and attributes in an inheritance hierarchy.

It is especially important in multiple inheritance.

```python
class A:
    pass

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass

print(D.mro())
```

Output:

```text
[<class '__main__.D'>, <class '__main__.B'>,
 <class '__main__.C'>, <class '__main__.A'>,
 <class 'object'>]
```

The `mro()` method displays the method resolution order.

### Advantages of Inheritance

- Code reusability.
- Reduces code duplication.
- Makes programs easier to extend.
- Helps organize related classes.

---

# 3. Polymorphism

### What is Polymorphism?

Polymorphism means **many forms**.

It allows the same method name, operation, or interface to behave differently depending on the object or data type involved.

### Example: Same Method Name, Different Behavior

```python
class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

d = Dog()
c = Cat()

d.sound()
c.sound()
```

Output:

```text
Bark
Meow
```

Both classes have a method named `sound()`, but each behaves differently.

### Types and Common Forms of Polymorphism

#### A. Method Overriding

A child class provides a different implementation of a parent class method.

```python
class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        print("Bark")

d = Dog()
d.sound()
```

Output:

```text
Bark
```

#### B. Duck Typing

Python focuses on what an object can do rather than its exact class.

If an object provides the required method, it can be used.

```python
class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

def make_sound(animal):
    animal.sound()

make_sound(Dog())
make_sound(Cat())
```

Output:

```text
Bark
Meow
```

The function `make_sound()` works with both objects because both provide `sound()`.

#### C. Method Overloading – Python's Approach

Method overloading traditionally means defining multiple methods with the same name but different parameter lists.

Python does not support traditional compile-time method overloading based on different parameter signatures. If we define the same method name multiple times in a class, the later definition replaces the earlier one.

However, similar behavior can be achieved using default arguments or variable-length arguments.

Example using default arguments:

```python
class Calculator:
    def add(self, a, b=0, c=0):
        print(a + b + c)

obj = Calculator()

obj.add(10)
obj.add(10, 20)
obj.add(10, 20, 30)
```

Output:

```text
10
30
60
```

### Advantages of Polymorphism

- Provides flexibility.
- Allows common interfaces for different objects.
- Makes code easier to extend.
- Reduces the need for separate functions for similar operations.

---

# 4. Encapsulation

### What is Encapsulation?

Encapsulation is the concept of combining data and the methods that operate on that data inside a single unit called a class.

It also involves controlling access to an object's internal data.

### Access Naming Conventions in Python

Python uses naming conventions to indicate the intended visibility of attributes.

#### A. Public Members

Public members can be accessed from outside the class.

```python
class Student:
    def __init__(self):
        self.name = "Arun"

s = Student()

print(s.name)
```

Output:

```text
Arun
```

#### B. Protected Members

A single leading underscore indicates that an attribute or method is intended for internal or subclass use.

```python
class Student:
    def __init__(self):
        self._age = 20

s = Student()

print(s._age)
```

Output:

```text
20
```

Note: `_age` is still accessible from outside the class. The underscore is a convention, not strict access control.

#### C. Private Members

A double leading underscore triggers name mangling, making accidental access from outside the class less likely.

```python
class Student:
    def __init__(self):
        self.__marks = 90

s = Student()

print(s.__marks)
```

Output:

```text
AttributeError
```

The attribute is name-mangled internally.

### Accessing Private Data Using Methods

We can provide public methods to read or modify internal data.

```python
class Student:
    def __init__(self, marks):
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")

s = Student(85)

print(s.get_marks())

s.set_marks(95)

print(s.get_marks())
```

Output:

```text
85
95
```

### Advantages of Encapsulation

- Organizes data and related methods together.
- Helps protect internal data from accidental modification.
- Allows validation before changing values.
- Makes programs easier to maintain.

---

# 5. Abstraction

### What is Abstraction?

Abstraction means hiding unnecessary implementation details and showing only the essential features to the user.

It focuses on **what an object does rather than how it does it**.

### Real-World Example

Consider an ATM machine.

A user can:
- Withdraw money.
- Check balance.
- Deposit money.

The user does not need to understand the internal banking operations that make these actions possible.

This is an example of abstraction.

### Abstract Classes in Python

Python provides the `abc` module to implement formal abstract classes.

An abstract class can define abstract methods that its concrete subclasses are required to implement.

### Syntax and Example

```python
from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

r = Rectangle(10, 5)

print("Area:", r.area())
```

Output:

```text
Area: 50
```

Explanation:

- `ABC` is the base class for defining abstract base classes.
- `@abstractmethod` marks a method as abstract.
- `Shape` is an abstract class.
- `area()` is an abstract method.
- `Rectangle` implements the abstract method.
- We create an object of `Rectangle`, not `Shape`.

### What Happens If We Do Not Implement the Abstract Method?

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    pass

r = Rectangle()
```

Output:

```text
TypeError
```

Python raises a `TypeError` because `Rectangle` has not implemented the required abstract method.

### Advantages of Abstraction

- Hides implementation complexity.
- Provides a common interface.
- Makes large programs easier to design.
- Helps enforce required methods in subclasses.

---

# 6. Comparison of the Four Principles

| Principle | Main Idea | Purpose |
|---|---|---|
| Inheritance | Acquiring features from another class | Code reuse |
| Polymorphism | Same interface, different behavior | Flexibility |
| Encapsulation | Bundling data and methods, controlling access | Data organization and protection |
| Abstraction | Hiding implementation details | Simplicity |

### Easy Way to Remember

- **Inheritance:** Reuse.
- **Polymorphism:** Many forms.
- **Encapsulation:** Bundle and control.
- **Abstraction:** Hide complexity.

---

# 7. Combined Example Using OOP Principles

The following example demonstrates all four principles together.

```python
from abc import ABC, abstractmethod

# Abstraction
class Employee(ABC):

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def calculate_salary(self):
        pass


# Inheritance
class FullTimeEmployee(Employee):

    def __init__(self, name, salary):
        super().__init__(name)
        self.__salary = salary  # Encapsulation

    def calculate_salary(self):
        return self.__salary


class PartTimeEmployee(Employee):

    def __init__(self, name, hours, rate):
        super().__init__(name)
        self.hours = hours
        self.rate = rate

    def calculate_salary(self):
        return self.hours * self.rate


# Polymorphism
employees = [
    FullTimeEmployee("Arun", 30000),
    PartTimeEmployee("Rahul", 80, 200)
]

for employee in employees:
    print(employee.name, employee.calculate_salary())
```

Output:

```text
Arun 30000
Rahul 16000
```

Concepts demonstrated:

1. **Inheritance:** `FullTimeEmployee` and `PartTimeEmployee` inherit from `Employee`.
2. **Polymorphism:** Both classes implement `calculate_salary()` differently.
3. **Encapsulation:** `__salary` is a private-named attribute.
4. **Abstraction:** `Employee` defines an abstract method that subclasses must implement.

---

# 8. Common Mistakes

1. Forgetting to specify the parent class in the child class declaration.
2. Forgetting to call `super().__init__()` when parent initialization is needed.
3. Confusing method overriding with traditional method overloading.
4. Assuming a single underscore makes an attribute inaccessible.
5. Trying to instantiate an abstract class.
6. Forgetting to implement all required abstract methods.
7. Assuming Python supports traditional compile-time method overloading.

---

# 9. Practice Programs

Try implementing the following programs.

### Inheritance
1. Create a `Person` class and derive a `Student` class from it.
2. Demonstrate multiple inheritance using `Father`, `Mother`, and `Child` classes.
3. Create a multilevel inheritance example using `Vehicle`, `Car`, and `ElectricCar`.
4. Demonstrate method overriding using `Animal` and `Dog`.

### Polymorphism
5. Create `Circle` and `Rectangle` classes with the same `area()` method.
6. Write a function that accepts different objects and calls their `display()` method.
7. Demonstrate flexible arguments using a method with default parameters.

### Encapsulation
8. Create a `BankAccount` class with a private-named balance attribute.
9. Implement deposit and withdrawal methods with balance validation.
10. Create a `Student` class with a marks property and setter validation.

### Abstraction
11. Create an abstract class `Vehicle` with an abstract method `start()`.
12. Derive `Car` and `Bike` classes and implement their `start()` methods.
13. Create an abstract `Shape` class with an abstract `area()` method.

---

# 10. Quick Revision Questions

1. What are the four major principles of OOP?
2. What is inheritance?
3. What is the difference between a parent class and a child class?
4. Explain the five types of inheritance.
5. What is multiple inheritance?
6. What is the purpose of `super()`?
7. What is method overriding?
8. What is polymorphism?
9. What is operator overloading?
10. Does Python support traditional method overloading?
11. What is encapsulation?
12. What is the difference between public, protected, and private naming conventions?
13. What is name mangling?
14. What are getter and setter methods?
15. What is abstraction?
16. What is an abstract class?
17. What is the purpose of `ABC`?
28. What is the purpose of `@abstractmethod`?

---

## 11. Final Revision Table

| Concept | Python Syntax / Feature |
|---|---|
| Inheritance | `class Child(Parent):` |
| Multiple Inheritance | `class C(A, B):` |
| Parent class method access | `super()` |
| Method Overriding | Redefining a parent method |
| MRO | `ClassName.mro()` |
| Abstract Class | `class A(ABC):` |
| Abstract Method | `@abstractmethod` |
| Private-named attribute | `self.__value` |
| Protected-named attribute | `self._value` |

**Remember:** The four principles are Inheritance, Polymorphism, Encapsulation, and Abstraction. These are the foundation of Object-Oriented Programming.