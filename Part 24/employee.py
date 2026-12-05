# Employee Salary

# Create a class Employee with name, employee ID, and basic salary.
# Requirements:
#     Calculate bonus.
#     Calculate the final salary.
#     Display all employee details.

class Employee:
    def __init__(self, eid, name, basicSalary):
        self.eid = eid
        self.name = name
        self.basicSalary = basicSalary

    def calculateSalary(self, bonus=0):
        effectiveSalary = self.basicSalary + (self.basicSalary * (bonus / 100))
        return effectiveSalary

    def displayDetails(self):
        print("Employee Details...")
        print(f"Employee Id: {self.eid}")
        print(f"Employee Name: {self.name}")
        print(f"Salary: {self.basicSalary}")

e = Employee(10, "Aswin", 50000)
print(e.calculateSalary(10))
e.displayDetails()