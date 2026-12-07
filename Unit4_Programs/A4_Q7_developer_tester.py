# Assignment 4 - Q7
# Base class Employee. Derived classes Developer and Tester.

class Employee:
    def __init__(self, employee_id, name):
        self.employee_id = employee_id
        self.name = name

class Developer(Employee):
    def __init__(self, employee_id, name, programming_language):
        super().__init__(employee_id, name)
        self.programming_language = programming_language

    def display(self):
        print("Employee ID:", self.employee_id)
        print("Name:", self.name)
        print("Role: Developer")
        print("Programming Language:", self.programming_language)

class Tester(Employee):
    def __init__(self, employee_id, name, testing_tool):
        super().__init__(employee_id, name)
        self.testing_tool = testing_tool

    def display(self):
        print("Employee ID:", self.employee_id)
        print("Name:", self.name)
        print("Role: Tester")
        print("Testing Tool:", self.testing_tool)

dev = Developer("D001", "Priya Mehta", "Python")
tester = Tester("T002", "Ravi Kumar", "Selenium")

print("Developer Details:")
print("-" * 25)
dev.display()
print("\nTester Details:")
print("-" * 25)
tester.display()

# -------Output-------
# Developer Details:
# Employee ID: D001
# Name: Priya Mehta
# Role: Developer
# Programming Language: Python
# Tester Details:
# Employee ID: T002
# Name: Ravi Kumar
# Role: Tester
# Testing Tool: Selenium
