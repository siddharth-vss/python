# Assignment 5 - Q4
# Create a Student table in MySQL and insert multiple student records.
#
# Prerequisites:
#   pip install mysql-connector-python
#   MySQL running locally with a database named 'college_db'
#
# Run this SQL first in MySQL Workbench:
#   CREATE DATABASE IF NOT EXISTS college_db;

import mysql.connector

# --- Database Connection ---
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",       # change to your MySQL password
    database="college_db"
)
cursor = conn.cursor()

# --- Create Student Table ---
cursor.execute("""
    CREATE TABLE IF NOT EXISTS Student (
        student_id   INT PRIMARY KEY AUTO_INCREMENT,
        name         VARCHAR(100) NOT NULL,
        course       VARCHAR(50)  NOT NULL,
        semester     INT          NOT NULL,
        marks        FLOAT        NOT NULL
    )
""")
print("Student table created (or already exists).")

# --- Insert Multiple Student Records ---
students = [
    ("Alice Sharma",   "MCA", 3, 85.5),
    ("Bob Mehta",      "MCA", 3, 72.0),
    ("Charlie Verma",  "MCA", 3, 91.0),
    ("Diana Patel",    "MCA", 3, 68.5),
    ("Eve Nair",       "MCA", 3, 78.0),
]

insert_query = "INSERT INTO Student (name, course, semester, marks) VALUES (%s, %s, %s, %s)"
cursor.executemany(insert_query, students)
conn.commit()
print(cursor.rowcount, "student records inserted.")

# --- Display All Records ---
cursor.execute("SELECT * FROM Student")
records = cursor.fetchall()
print("\nStudent Records:")
print(f"{'ID':<5} {'Name':<20} {'Course':<8} {'Semester':<10} {'Marks'}")
print("-" * 55)
for row in records:
    print(f"{row[0]:<5} {row[1]:<20} {row[2]:<8} {row[3]:<10} {row[4]}")

cursor.close()
conn.close()
print("\nConnection closed.")

# -------Output-------
# Student table created (or already exists).
# 5 student records inserted.
#
# Student Records:
# ID    Name                 Course   Semester   Marks
# -------------------------------------------------------
# 1     Alice Sharma         MCA      3          85.5
# 2     Bob Mehta            MCA      3          72.0
# 3     Charlie Verma        MCA      3          91.0
# 4     Diana Patel          MCA      3          68.5
# 5     Eve Nair             MCA      3          78.0
