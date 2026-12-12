# Parent Class
class Employee:
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id

    def show_basic(self):
        print(f"ID: {self.emp_id} | Name: {self.name}")

# Child Class inheriting from Employee
class DET_Engineer(Employee):
    def show_role(self, branch):
        print(f"Role: Diploma Engineer Trainee | Branch: {branch}")

# Creating object of Child Class
eng = DET_Engineer("Abhishek", "LNT101")
eng.show_basic()       # Calling Parent method
eng.show_role("CSE")   # Calling Child method