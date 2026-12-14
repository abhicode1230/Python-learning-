import sqlite3

# 1. Connect to database (creates 'college.db' automatically)
conn = sqlite3.connect("college.db")
cursor = conn.cursor()

# 2. SQL Query: Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    roll_no INTEGER PRIMARY KEY,
    name TEXT,
    branch TEXT,
    marks INTEGER
)
""")

# 3. SQL Query: Insert Data into Table
cursor.execute("INSERT OR IGNORE INTO students VALUES (101, 'Abhishek', 'CSE', 80)")
cursor.execute("INSERT OR IGNORE INTO students VALUES (102, 'Rahul', 'CSE', 72)")
cursor.execute("INSERT OR IGNORE INTO students VALUES (103, 'Priya', 'IT', 85)")

# Save changes and close
conn.commit()
conn.close()

print("Success! Database 'college.db' created and 3 student records saved!")