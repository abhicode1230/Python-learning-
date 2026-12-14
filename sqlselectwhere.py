import sqlite3

conn = sqlite3.connect("college.db")
cursor = conn.cursor()

# Query 1: Fetch all students (SELECT *)
print("--- ALL STUDENTS IN DATABASE ---")
cursor.execute("SELECT * FROM students")
all_rows = cursor.fetchall()

for row in all_rows:
    print(f"Roll No: {row[0]} | Name: {row[1]} | Branch: {row[2]} | Marks: {row[3]}%")

# Query 2: Filter using WHERE (Students with marks >= 75)
print("\n--- STUDENTS ELIGIBLE FOR HONOURS (>= 75%) ---")
cursor.execute("SELECT name, marks FROM students WHERE marks >= 75")
top_students = cursor.fetchall()

for s in top_students:
    print(f"Name: {s[0]} | Marks: {s[1]}%")

conn.close()