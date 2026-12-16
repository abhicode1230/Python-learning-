import sqlite3

conn = sqlite3.connect("college.db")
cursor = conn.cursor()

# COUNT: Total number of students
cursor.execute("SELECT COUNT(*) FROM students")
total_students = cursor.fetchone()[0]

# AVG: Average marks of all students
cursor.execute("SELECT AVG(marks) FROM students")
avg_marks = cursor.fetchone()[0]

# MAX: Highest marks in the class
cursor.execute("SELECT MAX(marks) FROM students")
top_marks = cursor.fetchone()[0]

print("--- COLLEGE SUMMARY REPORT ---")
print("Total Students:", total_students)
print("Average Marks:", round(avg_marks, 2), "%")
print("Highest Marks:", top_marks, "%")

conn.close()