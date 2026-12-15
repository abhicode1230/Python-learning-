import sqlite3

conn = sqlite3.connect("college.db")
cursor = conn.cursor()

# 1. UPDATE Query: Updating marks of Roll No 102
cursor.execute("UPDATE students SET marks = 82 WHERE roll_no = 102")
print("Updated marks for Roll No 102!")

# 2. DELETE Query: Removing a record (if exists)
del_roll = int(input("Enter Roll No to delete from database (e.g. 103): "))
cursor.execute("DELETE FROM students WHERE roll_no = ?", (del_roll,))
print(f"Deleted record for Roll No {del_roll} (if it existed).")

conn.commit()

# Show final table data
print("\n--- FINAL DATABASE RECORDS ---")
cursor.execute("SELECT * FROM students")
for row in cursor.fetchall():
    print(f"Roll: {row[0]} | Name: {row[1]} | Branch: {row[2]} | Marks: {row[3]}%")

conn.close()