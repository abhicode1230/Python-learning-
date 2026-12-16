import sqlite3

conn = sqlite3.connect("college.db")
cursor = conn.cursor()

# 1. Create a second table 'fees'
cursor.execute("""
CREATE TABLE IF NOT EXISTS fees (
    roll_no INTEGER PRIMARY KEY,
    amount_paid INTEGER,
    status TEXT
)
""")

# 2. Insert fee records
cursor.execute("INSERT OR IGNORE INTO fees VALUES (101, 15000, 'Paid')")
cursor.execute("INSERT OR IGNORE INTO fees VALUES (102, 5000, 'Pending')")
conn.commit()

# 3. JOIN Query: Combine 'students' and 'fees' tables using roll_no
print("--- STUDENT FEE REPORT (SQL JOIN) ---")
cursor.execute("""
SELECT students.roll_no, students.name, fees.amount_paid, fees.status
FROM students
INNER JOIN fees ON students.roll_no = fees.roll_no
""")

for row in cursor.fetchall():
    print(f"Roll: {row[0]} | Name: {row[1]} | Paid: Rs. {row[2]} | Status: {row[3]}")

conn.close()