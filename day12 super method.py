class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, roll_no):
        super().__init__(name, age)  # Passing name and age to Parent class
        self.roll_no = roll_no

    def display(self):
        print(f"Roll No: {self.roll_no} | Name: {self.name} | Age: {self.age}")

s1 = Student("Abhishek", 20, "CSE-01")
s1.display()