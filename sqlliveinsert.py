import sqlite3

conn = sqlite3.connect("college.db")
cursor = conn.cursor()

# Taking live input from user
roll = int(input("Enter new Roll No: "))
name = input("Enter Student Name: ")
branch = input("Enter Branch (e.g. CSE): ")
marks = int(input("Enter Marks (%): "))

# Safe SQL Insert using '?' placeholders
cursor.execute("INSERT INTO students (roll_no, name, branch, marks) VALUES (?, ?, ?, ?)", 
               (roll, name, branch, marks))

conn.commit()
print(f"\nSuccess! {name} has been permanently added to the database.")

# Show updated list
cursor.execute("SELECT * FROM students")
for row in cursor.fetchall():
    print(row)

conn.close()