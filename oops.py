class Student:
    def __init__(self, roll_no, name, branch):
        self.roll_no = roll_no
        self.name = name
        self.branch = branch

    def display(self):
        print(f"Roll No: {self.roll_no} | Name: {self.name} | Branch: {self.branch}")

students_list = []

while True:
    print("\n--- STUDENT RECORD SYSTEM (OOPs) ---")
    print("1. Add New Student")
    print("2. View All Students")
    print("3. Exit")
    
    choice = input("Enter your choice (1-3): ")
    
    if choice == '1':
        r = input("Enter Roll No: ")
        n = input("Enter Student Name: ")
        b = input("Enter Branch: ")
        new_student = Student(r, n, b)
        students_list.append(new_student)
        print("Student added successfully!")
        
    elif choice == '2':
        print("\n--- LIST OF STUDENTS ---")
        if len(students_list) == 0:
            print("No students found!")
        else:
            for s in students_list:
                s.display()
                
    elif choice == '3':
        print("Exiting system. Goodbye!")
        break
    else:
        print("Invalid choice! Try again.")