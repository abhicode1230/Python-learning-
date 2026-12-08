student ={
    "name": "Abhishek",
    "roll_number": 123,
    "branch": "CSE",
    "percentage": 85.5
}

print("Student Name:", student["name"])
print("Student Percentage:", student["percentage"])

#updating percentage and adding fee status
student["percentage"] = 90.0
student["fee_status"] = "Paid"

print("Updated Student Info:", student)