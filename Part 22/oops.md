# Python Object-Oriented Programming (OOP) – Cheat Sheet

## 1. What is Object-Oriented Programming?

Object-Oriented Programming (OOP) is a programming approach in which programs are organized using **classes and objects**.

Instead of writing a program entirely using functions and variables, OOP allows us to combine related data and functions into a single unit called an object.

### Real-world example

Consider a **Car**.

A car has:
- Data: brand, color, speed, model
- Actions: start, stop, accelerate, brake

In Python:
- Data is represented using **attributes**.
- Actions are represented using **methods**.

### Why use OOP?
- Organizes code into logical units.
- Makes programs easier to understand.
- Helps represent real-world entities.
- Makes code easier to maintain and reuse.

---

## 2. What is a Class?

A **class** is a blueprint or template used to create objects.

It defines the attributes and methods that its objects can have.

### Syntax

```python
class ClassName:
    # Attributes and methods
    pass
```

### Example

```python
class Student:
    name = "Arun"
    age = 20
```

Here:
- `class` is the keyword used to define a class.
- `Student` is the class name.
- `name` and `age` are class attributes.

**Important:** Creating a class does not automatically create an object.

---

## 3. What is an Object?

An **object** is an instance of a class.

A class is the blueprint, while an object is an actual entity created using that blueprint.

### Example

```python
class Student:
    name = "Arun"
    age = 20

s1 = Student()

print(s1.name)
print(s1.age)
```

Output:

```text
Arun
20
```

Explanation:
- `Student` is the class.
- `s1` is an object of the `Student` class.
- `Student()` creates an object.
- `s1.name` accesses the object's attribute.

We can create multiple objects from the same class:

```python
s1 = Student()
s2 = Student()
s3 = Student()
```

All three are separate objects of the same class.

---

## 4. Attributes in Python

Attributes are variables associated with a class or an object. They represent the data or properties of an object.

There are two basic types to understand initially.

### A. Class Attributes

Class attributes are defined directly inside a class, outside its methods.

They are shared through the class and can be accessed using the class name or an object.

```python
class Student:
    college = "ABC College"

s1 = Student()
s2 = Student()

print(Student.college)
print(s1.college)
print(s2.college)
```

Output:

```text
ABC College
ABC College
ABC College
```

### B. Instance Attributes

Instance attributes belong to individual objects.

They are commonly created using `self` inside the constructor or another instance method.

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Arun", 20)
s2 = Student("Rahul", 21)

print(s1.name)
print(s2.name)
```

Output:

```text
Arun
Rahul
```

Here, each object has its own `name` and `age`.

### Class Attributes vs Instance Attributes

| Class Attribute | Instance Attribute |
|---|---|
| Belongs to the class | Belongs to an individual object |
| Shared through the class | Each object can have its own value |
| Usually defined directly inside the class | Commonly defined using `self` |
| Accessed using class name or object | Accessed using object |

---

## 5. What is `self` in Python?

`self` represents the current object of a class.

It is used inside instance methods to access the attributes and other methods belonging to that particular object.

### Example

```python
class Student:
    def display(self):
        print("Hello, Student!")

s1 = Student()
s1.display()
```

Output:

```text
Hello, Student!
```

### Example with Instance Attributes

```python
class Student:
    def set_details(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

s1 = Student()
s1.set_details("Arun", 20)
s1.display()
```

Output:

```text
Name: Arun
Age: 20
```

### Important points about `self`

- `self` refers to the current object.
- It is the first parameter of an instance method.
- It allows each object to access its own attributes.
- `self` is a naming convention, not a Python keyword. Another name is technically possible, but `self` should be used.
- When calling a method through an object, Python supplies the object as the first argument automatically.

---

## 6. What are Methods?

Methods are functions defined inside a class.

They describe the actions that objects can perform.

### Example

```python
class Calculator:
    def add(self, a, b):
        print("Sum:", a + b)

    def subtract(self, a, b):
        print("Difference:", a - b)

c1 = Calculator()

c1.add(10, 5)
c1.subtract(10, 5)
```

Output:

```text
Sum: 15
Difference: 5
```

Here:
- `add()` is a method.
- `subtract()` is a method.
- `c1` is the object used to call them.

### Function vs Method

| Function | Method |
|---|---|
| Defined independently | Defined inside a class |
| Called directly by its name | Commonly called through an object |
| Not automatically associated with an object | Can operate on an object through `self` |

---

## 7. Constructor – `__init__()`

A constructor is commonly described as a special method that initializes an object when it is created.

In Python, `__init__()` is the initializer method. It is automatically called after a new instance has been created.

### Syntax

```python
class ClassName:
    def __init__(self):
        # Initialization statements
        pass
```

### Example

```python
class Student:
    def __init__(self):
        print("Student object created")

s1 = Student()
s2 = Student()
```

Output:

```text
Student object created
Student object created
```

The `__init__()` method runs once for each object created.

### Constructor with Parameters

We can pass values while creating an object.

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Arun", 20)
s2 = Student("Rahul", 21)

print(s1.name, s1.age)
print(s2.name, s2.age)
```

Output:

```text
Arun 20
Rahul 21
```

### Important points

- `__init__()` is automatically called during object initialization.
- It is used to initialize instance attributes.
- `self` represents the newly created object.
- Parameters can be passed to initialize objects with different values.
- If no custom `__init__()` is defined, Python provides a default initialization behavior.

---

## 8. Types of Methods – Introduction

Python classes can contain different types of methods.

### A. Instance Method

An instance method works with an individual object.

It takes `self` as its first parameter.

```python
class Student:
    def display(self):
        print("This is an instance method")

s1 = Student()
s1.display()
```

### B. Class Method

A class method works with the class itself.

It uses the `@classmethod` decorator and takes `cls` as its first parameter.

```python
class Student:
    college = "ABC College"

    @classmethod
    def show_college(cls):
        print(cls.college)

Student.show_college()
```

Output:

```text
ABC College
```

Here, `cls` refers to the class.

### C. Static Method

A static method does not automatically receive `self` or `cls`.

It uses the `@staticmethod` decorator.

```python
class Calculator:
    @staticmethod
    def add(a, b):
        print(a + b)

Calculator.add(10, 20)
```

Output:

```text
30
```

### Comparison

| Instance Method | Class Method | Static Method |
|---|---|---|
| Uses `self` | Uses `cls` | No automatic first argument |
| Works with object data | Works with class data | General utility related to the class |
| No decorator required | `@classmethod` | `@staticmethod` |

---

## 9. Accessing and Modifying Object Attributes

We can access and change attributes using the dot (`.`) operator.

### Example

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Arun", 20)

print(s1.name)

s1.name = "Rahul"

print(s1.name)
```

Output:

```text
Arun
Rahul
```

### Adding a New Attribute to an Object

Python allows us to add attributes to an object after creating it.

```python
class Student:
    pass

s1 = Student()

s1.name = "Arun"
s1.age = 20

print(s1.name)
print(s1.age)
```

Output:

```text
Arun
20
```

Note: Adding an attribute to one object does not automatically add it to other objects.

---

## 10. The `del` Keyword

The `del` keyword can be used to delete an object attribute or remove a variable referring to an object.

### Deleting an Attribute

```python
class Student:
    def __init__(self):
        self.name = "Arun"
        self.age = 20

s1 = Student()

del s1.age

print(s1.name)
```

Output:

```text
Arun
```

Trying to access `s1.age` after deletion raises an `AttributeError`.

### Deleting an Object Reference

```python
class Student:
    pass

s1 = Student()

del s1
```

This removes the variable `s1`. It does not necessarily mean the object is immediately destroyed; other references may still exist.

---

## 11. The `type()` and `isinstance()` Functions

These built-in functions help identify an object's type.

### `type()`

Returns the type of an object.

```python
class Student:
    pass

s1 = Student()

print(type(s1))
```

Output:

```text
<class '__main__.Student'>
```

### `isinstance()`

Checks whether an object is an instance of a specified class or type.

```python
class Student:
    pass

s1 = Student()

print(isinstance(s1, Student))
```

Output:

```text
True
```

---

## 12. Complete Example – Student Class

This example combines the concepts introduced so far.

```python
class Student:

    college = "ABC College"

    def __init__(self, name, roll_no, mark):
        self.name = name
        self.roll_no = roll_no
        self.mark = mark

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Mark:", self.mark)
        print("College:", Student.college)

    def result(self):
        if self.mark >= 40:
            print("Result: Passed")
        else:
            print("Result: Failed")


s1 = Student("Arun", 101, 85)
s2 = Student("Rahul", 102, 35)

s1.display()
s1.result()

print()

s2.display()
s2.result()
```

Output:

```text
Name: Arun
Roll Number: 101
Mark: 85
College: ABC College
Result: Passed

Name: Rahul
Roll Number: 102
Mark: 35
College: ABC College
Result: Failed
```

Concepts used:
- Class: `Student`
- Objects: `s1`, `s2`
- Class attribute: `college`
- Instance attributes: `name`, `roll_no`, `mark`
- Constructor/initializer: `__init__()`
- Instance methods: `display()`, `result()`
- `self`: Refers to the current object

---

## 13. Important Terminology

| Term | Meaning |
|---|---|
| OOP | Object-Oriented Programming |
| Class | Blueprint for creating objects |
| Object | Instance of a class |
| Attribute | Variable associated with a class or object |
| Instance Attribute | Attribute belonging to an individual object |
| Class Attribute | Attribute associated with the class |
| Method | Function defined inside a class |
| `self` | Reference to the current object |
| `cls` | Reference to the class in a class method |
| Constructor / Initializer | `__init__()`, used to initialize an object |
| Instantiation | Creating an object from a class |
| `@classmethod` | Decorator used to define a class method |
| `@staticmethod` | Decorator used to define a static method |

---

## 14. Common Mistakes

### Mistake 1: Forgetting `self`

Incorrect:

```python
class Student:
    def display():
        print("Hello")
```

Correct:

```python
class Student:
    def display(self):
        print("Hello")
```

### Mistake 2: Calling a Method Without Parentheses

Incorrect:

```python
s1.display
```

Correct:

```python
s1.display()
```

### Mistake 3: Confusing Class and Object

```python
class Student:
    pass

s1 = Student()
```

`Student` is the class, while `s1` is the object.

### Mistake 4: Using an Attribute Before Creating It

```python
class Student:
    def display(self):
        print(self.name)

s1 = Student()
s1.display()
```

This raises an `AttributeError` because `name` was never created.

### Mistake 5: Incorrect Constructor Name

Incorrect:

```python
class Student:
    def init(self):
        print("Created")
```

Correct:

```python
class Student:
    def __init__(self):
        print("Created")
```

The special method must be spelled exactly as `__init__`.

---

## 15. Practice Programs

Try writing these programs using classes and objects.

1. **Car Class:** Create a `Car` class with brand, model, and color. Create two objects and display their details.
2. **Employee Class:** Create an employee class with name, employee ID, and salary. Initialize the values using `__init__()`.
3. **Rectangle Class:** Create a class with length and breadth. Write methods to calculate area and perimeter.
4. **Circle Class:** Create a class with radius. Write methods to calculate area and circumference.
5. **Bank Account Class:** Create a class with account holder name and balance. Add methods to deposit and display the balance.
6. **Book Class:** Create a class with title, author, and price. Create three objects and display their information.
7. **Calculator Class:** Create methods for addition, subtraction, multiplication, and division.
8. **Product Class:** Create a class with product name and price. Create a method to calculate the price after applying a discount.

---

## 16. Quick Revision Questions

1. What is Object-Oriented Programming?
2. What is a class?
3. What is an object?
4. What is the difference between a class and an object?
5. What are attributes?
6. What is the difference between class attributes and instance attributes?
7. What is the purpose of `self`?
8. What are methods?
9. What is `__init__()`?
10. When is `__init__()` called?
11. What is the difference between a function and a method?
12. What is the difference between an instance method and a class method?
13. What is the purpose of `@staticmethod`?
14. How can we modify an object's attribute?
15. What is the purpose of the `del` keyword?
16. What is the difference between `type()` and `isinstance()`?

---

## 17. Scope of This Part

This cheat sheet covers the introduction and basic building blocks of OOP in Python.

**Suggested learning order:** Class → Object → Attributes → `self` → Methods → `__init__()` → Types of Methods → Practice Programs.
