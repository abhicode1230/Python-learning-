try:
    with open("student_record.txt", "r") as file:
        records = file.readlines()
        if not records:
            print("No records found.")
        else:
            print("Student Records:")
            for record in records:
                print(record.strip())
except FileNotFoundError:
    print("Error: File not found.")