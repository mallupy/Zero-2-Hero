# Python Modules and Packages — Cheat Sheet

## 1. What is a Module?

A **module** is a Python file (`.py`) containing functions, variables, classes, or executable statements that can be reused in another Python program.

Instead of writing all the code in one file, we can divide our program into multiple modules.

### Example

Create a file named `calculator.py`:

```python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
```

Create another file named `main.py`:

```python
import calculator

print(calculator.add(10, 20))
print(calculator.subtract(20, 10))
```

Output:

```text
30
10
```

Here, `calculator.py` is a module.

## 2. Types of Modules

There are two commonly discussed categories:

### A. Built-in / Standard Library Modules

Python provides many modules that can be used without installing third-party packages.

Examples:

| Module | Purpose |
|---|---|
| `math` | Mathematical operations |
| `random` | Random number generation |
| `os` | Operating system operations |
| `sys` | Python interpreter information |
| `datetime` | Date and time operations |
| `time` | Time-related operations |
| `statistics` | Statistical calculations |
| `json` | JSON data handling |

Example using `math`:

```python
import math

print(math.sqrt(25))
print(math.factorial(5))
print(math.pi)
```

Output:

```text
5.0
120
3.141592653589793
```

Example using `random`:

```python
import random

print(random.randint(1, 10))
print(random.choice(["Red", "Blue", "Green"]))
```

### B. User-Defined Modules

Modules created by programmers themselves.

Example:

Create `my_module.py`:

```python
def greet(name):
    print("Hello", name)
```

Use it in `main.py`:

```python
import my_module

my_module.greet("Rahul")
```

Output:

```text
Hello Rahul
```

## 3. Different Ways to Import Modules

### A. Import the Entire Module

```python
import math

print(math.sqrt(16))
```

### B. Import Specific Functions

```python
from math import sqrt, factorial

print(sqrt(25))
print(factorial(5))
```

No need to use `math.` before the function names.

### C. Import with an Alias

```python
import math as m

print(m.sqrt(25))
```

Here, `m` is an alias for `math`.

### D. Import a Specific Function with an Alias

```python
from math import sqrt as s

print(s(36))
```

### E. Import Everything

```python
from math import *

print(sqrt(25))
print(factorial(5))
```

Note: `import *` is generally discouraged because it can cause naming conflicts and make code harder to understand.

## 4. What is a Package?

A **package** is a way of organizing related Python modules into directories.

It helps us manage large projects by grouping related code together.

### Example Package Structure

```text
MyProject/
│
├── main.py
│
└── calculator/
    ├── __init__.py
    ├── addition.py
    └── subtraction.py
```

Here:
- `MyProject` – Main project directory.
- `calculator` – Package directory.
- `__init__.py` – Package initialization file.
- `addition.py` – Module for addition.
- `subtraction.py` – Module for subtraction.

## 5. Creating a Custom Package

Let's create a calculator package.

### Step 1: Create a folder

```text
calculator
```

### Step 2: Create `__init__.py`

```python
# Package initialization file
```

### Step 3: Create `addition.py`

```python
def add(a, b):
    return a + b
```

### Step 4: Create `subtraction.py`

```python
def subtract(a, b):
    return a - b
```

### Step 5: Create `main.py`

```python
from calculator import addition
from calculator import subtraction

print(addition.add(10, 5))
print(subtraction.subtract(10, 5))
```

Output:

```text
15
5
```

Congratulations! You have created and used your own Python package.

## 6. What is __init__.py?

`__init__.py` is a special file used to initialize a regular Python package.

It can:
- Contain initialization code.
- Import selected functions from package modules.
- Define package-level variables.
- Control what is exposed through certain import patterns.

Example structure:

```text
calculator/
│
├── __init__.py
├── addition.py
└── subtraction.py
```

Inside `__init__.py`:

```python
from .addition import add
from .subtraction import subtract
```

Now in `main.py`:

```python
from calculator import add, subtract

print(add(10, 20))
print(subtract(20, 10))
```

Output:

```text
30
10
```

Note: Python also supports namespace packages without `__init__.py`, but regular packages commonly use this file.

## 7. Absolute and Relative Imports

### A. Absolute Import

Uses the full package path.

```python
from calculator.addition import add

print(add(10, 20))
```

### B. Relative Import

Uses dots to refer to modules within the same package.

Inside `calculator/__init__.py`:

```python
from .addition import add
from .subtraction import subtract
```

Here:
- `.` means the current package.
- `..` means the parent package.

Relative imports are normally used inside packages.

## 8. What is a Library?

A **library** is a collection of reusable code that helps programmers perform specific tasks.

Examples:

| Library | Purpose |
|---|---|
| NumPy | Numerical computing |
| Pandas | Data analysis |
| Matplotlib | Data visualization |
| Requests | HTTP requests |
| Pillow | Image processing |
| Pygame | Game development |
| Flask | Web development |
| Django | Web development |
| OpenCV | Computer vision |

A library may contain modules and packages.

Note: In everyday Python discussions, the terms library and package are sometimes used interchangeably.

## 9. What is pip?

`pip` is Python's package installer.

It is used to install, upgrade, and uninstall third-party packages.

### Check pip version

```bash
python -m pip --version
```

### Install a package

```bash
python -m pip install numpy
```

### Install a specific version

```bash
python -m pip install numpy==2.0.0
```

### Upgrade a package

```bash
python -m pip install --upgrade numpy
```

### Uninstall a package

```bash
python -m pip uninstall numpy
```

### List installed packages

```bash
python -m pip list
```

### Show package information

```bash
python -m pip show numpy
```

### Save installed packages to a file

```bash
python -m pip freeze > requirements.txt
```

### Install packages from requirements.txt

```bash
python -m pip install -r requirements.txt
```

## 10. What is PyPI?

**PyPI (Python Package Index)** is the official repository for Python packages.

Website: https://pypi.org/

Developers can:
- Publish Python packages.
- Download third-party packages.
- Search for available libraries.
- Read package documentation and installation instructions.

Example:

To install NumPy:

```bash
python -m pip install numpy
```

Python downloads the package from the configured package index, normally PyPI.

## 11. Using Third-Party Packages

Example using NumPy:

```bash
python -m pip install numpy
```

Python program:

```python
import numpy as np

numbers = np.array([10, 20, 30, 40])

print(numbers)
print(np.mean(numbers))
print(np.sum(numbers))
```

Output:

```text
[10 20 30 40]
25.0
100
```

Example using Requests:

```bash
python -m pip install requests
```

```python
import requests

response = requests.get("https://api.github.com")

print(response.status_code)
print(response.json())
```

## 12. What is a Virtual Environment?

A **virtual environment** is an isolated Python environment that maintains its own installed packages.

Why use it?

- Different projects can use different package versions.
- Prevents dependency conflicts.
- Keeps project dependencies organized.
- Makes projects easier to reproduce.

### Create a virtual environment

```bash
python -m venv myenv
```

### Activate on Windows

Command Prompt:

```bash
myenv\Scripts\activate
```

PowerShell:

```powershell
.\myenv\Scripts\Activate.ps1
```

### Activate on Linux / macOS

```bash
source myenv/bin/activate
```

### Install a package inside the environment

```bash
python -m pip install numpy
```

### Deactivate the environment

```bash
deactivate
```

## 13. Difference Between Module, Package and Library

| Feature | Module | Package | Library |
|---|---|---|---|
| Meaning | Single Python file | Organized collection of modules | Reusable code collection |
| Structure | `.py` file | Usually a directory | Can contain modules and packages |
| Purpose | Organize code | Organize related modules | Provide reusable functionality |
| Example | `math` | `email` | NumPy |

Remember:

- Module = A Python file.
- Package = A way to organize modules.
- Library = A collection of reusable functionality.

## 14. Important Special Variables

### `__name__`

Python assigns a special value to the `__name__` variable.

If a Python file is executed directly:

```python
print(__name__)
```

Output:

```text
__main__
```

If the file is imported as a module, its `__name__` is usually its module name.

### `if __name__ == "__main__":`

Used to execute certain code only when the file is run directly.

Example:

```python
def greet():
    print("Hello Python")

if __name__ == "__main__":
    greet()
```

If this file is imported into another program, `greet()` will not execute automatically.

## 15. Common Errors

| Error | Reason |
|---|---|
| `ModuleNotFoundError` | Module or package cannot be found |
| `ImportError` | Requested name cannot be imported |
| `ModuleNotFoundError: No module named 'numpy'` | NumPy is not available in the active environment |
| `AttributeError` | Requested attribute does not exist |
| `SyntaxError` | Invalid Python syntax |

### Example: ModuleNotFoundError

```python
import numpy
```

If NumPy is not installed in the active environment, Python raises:

```text
ModuleNotFoundError: No module named 'numpy'
```

Solution:

```bash
python -m pip install numpy
```

## 16. Practice Programs for Students

Beginner:
1. Create a custom module containing addition and subtraction functions.
2. Import the `math` module and calculate the square root of a number.
3. Generate random numbers using the `random` module.
4. Import specific functions from a module.
5. Use an alias while importing a module.

Intermediate:
6. Create a calculator package with separate modules for arithmetic operations.
7. Import functions using `__init__.py`.
8. Create a module containing student details and access its variables from another file.
9. Use the `datetime` module to display the current date and time.
10. Install and use the NumPy package.

Advanced:
11. Create a package containing modules for student management.
12. Create a virtual environment and install a third-party package.
13. Generate a `requirements.txt` file.
14. Create a Python project using multiple custom packages.
15. Use `if __name__ == "__main__":` to control program execution.

## 17. Questions to Ask Students

1. What is a module?
2. What is a package?
3. What is the difference between a module and a package?
4. What is the purpose of the `import` statement?
5. What is the difference between `import math` and `from math import sqrt`?
6. What is an alias in Python?
7. What is the purpose of `__init__.py`?
8. What is pip?
9. What is PyPI?
10. What is the difference between built-in and third-party modules?
11. What is a virtual environment?
12. What is `requirements.txt`?
13. What is the purpose of `__name__`?
14. What is the difference between absolute and relative imports?
15. Can a package contain multiple modules?

## 18. Quick Revision Table

| Concept | Syntax / Example |
|---|---|
| Import module | `import math` |
| Import function | `from math import sqrt` |
| Import alias | `import numpy as np` |
| User-defined module | `my_module.py` |
| Package initialization | `__init__.py` |
| Absolute import | `from pkg.module import func` |
| Relative import | `from .module import func` |
| Install package | `python -m pip install numpy` |
| Uninstall package | `python -m pip uninstall numpy` |
| Upgrade package | `python -m pip install --upgrade numpy` |
| List packages | `python -m pip list` |
| Create environment | `python -m venv myenv` |
| Save dependencies | `python -m pip freeze > requirements.txt` |
| Run directly check | `if __name__ == "__main__":` |

**Final Takeaway:**

Modules help divide Python programs into reusable files. Packages organize related modules into directories. Libraries provide reusable functionality, while pip helps install and manage third-party packages.