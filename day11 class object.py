class Student:
    college = "Government Polytechnic"  # Common for all students

    def show_info(self, name, branch):
        print("Name:", name, "| Branch:", branch, "| College:", self.college)

# Creating Objects from Student Class
s1 = Student()
s2 = Student()

s1.show_info("Abhishek", "CSE")
s2.show_info("Rahul", "Mechanical")