import sqlite3

conn = sqlite3.connect("college.db")
cursor = conn.cursor()

# Ensure table exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS fee_records (
    roll_no INTEGER PRIMARY KEY,
    name TEXT,
    amount_paid INTEGER
)
""")
conn.commit()

while True:
    print("\n=== STUDENT FEE MANAGER (SQL DATABASE) ===")
    print("1. Add Student Fee")
    print("2. View All Fee Records")
    print("3. Exit")
    
    choice = input("Choose option (1-3): ")
    
    if choice == '1':
        roll = int(input("Enter Roll No: "))
        name = input("Enter Student Name: ")
        amount = int(input("Enter Fee Amount Paid (Rs.): "))
        
        cursor.execute("INSERT OR REPLACE INTO fee_records VALUES (?, ?, ?)", (roll, name, amount))
        conn.commit()
        print(f"Receipt Generated: Rs. {amount} saved for {name}!")
        
    elif choice == '2':
        print("\n--- ALL FEE RECORDS ---")
        cursor.execute("SELECT * FROM fee_records")
        for row in cursor.fetchall():
            print(f"Roll No: {row[0]} | Name: {row[1]} | Paid: Rs. {row[2]}")
            
    elif choice == '3':
        print("Database closed. Goodbye!")
        break
    else:
        print("Invalid option! Please choose 1, 2, or 3.")

conn.close()