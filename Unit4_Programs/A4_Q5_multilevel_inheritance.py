# Assignment 4 - Q5
# Multilevel inheritance: Person -> Employee -> Manager.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Employee(Person):
    def __init__(self, name, age, employee_id, salary):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.salary = salary

class Manager(Employee):
    def __init__(self, name, age, employee_id, salary, department, designation):
        super().__init__(name, age, employee_id, salary)
        self.department = department
        self.designation = designation

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.employee_id)
        print("Salary: Rs.", self.salary)
        print("Department:", self.department)
        print("Designation:", self.designation)

m = Manager("Amit Verma", 38, "EMP1001", 95000, "Engineering", "Senior Manager")
print("Manager Details:")
print("-" * 30)
m.display()

# -------Output-------
# Manager Details:
# Name: Amit Verma
# Age: 38
# Employee ID: EMP1001
# Salary: Rs. 95000
# Department: Engineering
# Designation: Senior Manager
