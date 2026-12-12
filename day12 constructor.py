class Employee:
    def __init__(self, name, role, salary):
        self.name = name
        self.role = role
        self.salary = salary

    def display_details(self):
        print(f"Employee: {self.name} | Role: {self.role} | Salary: Rs. {self.salary}")

# Creating L&T DET Employee Objects
emp1 = Employee("Abhishek", "Diploma Engineer Trainee", 25000)
emp2 = Employee("Priya", "Software Tester", 28000)

emp1.display_details()
emp2.display_details()