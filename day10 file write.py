name = input("Enter student name: ")
branch = input("Enter branch: ")
fee = input("Enter fee paid (Rs.): ")

# 'a' mode appends (adds) new data without deleting old records
with open("student_record.txt", "a") as file:
    file.write(f"Name: {name} | Branch: {branch} | Fee Paid: Rs. {fee}\n")

print("Success! Record saved permanently in student_record.txt")