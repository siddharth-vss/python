# Assignment 5 - Q5
# Menu-driven MySQL program to manage Company and Department records.
#
# Tables:
#   company    (company_id, company_name, city, address, pincode)
#   department (dept_id, dept_name, company_id)
#
# Prerequisites:
#   pip install mysql-connector-python
#   MySQL running locally with a database named 'company_db'
#
# Run this SQL first in MySQL Workbench:
#   CREATE DATABASE IF NOT EXISTS company_db;

import mysql.connector

# --- Connection ---
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",       # change to your MySQL password
        database="company_db"
    )

# --- Create Tables ---
def create_tables():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS company (
            company_id   INT PRIMARY KEY AUTO_INCREMENT,
            company_name VARCHAR(100) NOT NULL,
            city         VARCHAR(50)  NOT NULL,
            address      VARCHAR(200),
            pincode      VARCHAR(10)
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS department (
            dept_id    INT PRIMARY KEY AUTO_INCREMENT,
            dept_name  VARCHAR(100) NOT NULL,
            company_id INT,
            FOREIGN KEY (company_id) REFERENCES company(company_id) ON DELETE CASCADE
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()
    print("Tables created successfully.")

# --- 1. Insert Records ---
def insert_records():
    conn = get_connection()
    cursor = conn.cursor()

    companies = [
        ("TechCorp Pvt Ltd",  "Mumbai",    "123 MG Road",       "400001"),
        ("Infosys Ltd",       "Bangalore", "Electronics City",  "560100"),
        ("Wipro Technologies","Pune",       "Hinjewadi Phase 1", "411057"),
    ]
    cursor.executemany(
        "INSERT INTO company (company_name, city, address, pincode) VALUES (%s,%s,%s,%s)",
        companies
    )

    departments = [
        ("Engineering",    1),
        ("Human Resources",1),
        ("Finance",        2),
        ("Development",    2),
        ("Testing",        3),
        ("Management",     3),
    ]
    cursor.executemany(
        "INSERT INTO department (dept_name, company_id) VALUES (%s,%s)",
        departments
    )

    conn.commit()
    print(f"Inserted {len(companies)} company records and {len(departments)} department records.")
    cursor.close()
    conn.close()

# --- 2. Display All Companies ---
def display_companies():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM company")
    rows = cursor.fetchall()
    print(f"\n{'ID':<5} {'Company Name':<25} {'City':<12} {'Address':<25} {'Pincode'}")
    print("-" * 75)
    for row in rows:
        print(f"{row[0]:<5} {row[1]:<25} {row[2]:<12} {row[3]:<25} {row[4]}")
    cursor.close()
    conn.close()

# --- 3. Display All Departments ---
def display_departments():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM department")
    rows = cursor.fetchall()
    print(f"\n{'Dept ID':<10} {'Dept Name':<25} {'Company ID'}")
    print("-" * 45)
    for row in rows:
        print(f"{row[0]:<10} {row[1]:<25} {row[2]}")
    cursor.close()
    conn.close()

# --- 4. Update Company ---
def update_company():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE company SET city = %s, pincode = %s WHERE company_id = %s",
        ("Hyderabad", "500001", 1)
    )
    conn.commit()
    print(f"Updated {cursor.rowcount} company record(s).")
    cursor.close()
    conn.close()

# --- 5. Update Department ---
def update_department():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE department SET dept_name = %s WHERE dept_id = %s",
        ("Quality Assurance", 5)
    )
    conn.commit()
    print(f"Updated {cursor.rowcount} department record(s).")
    cursor.close()
    conn.close()

# --- 6. Delete Company ---
def delete_company():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM company WHERE company_id = %s", (3,))
    conn.commit()
    print(f"Deleted {cursor.rowcount} company record(s).")
    cursor.close()
    conn.close()

# --- 7. Delete Department ---
def delete_department():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM department WHERE dept_id = %s", (6,))
    conn.commit()
    print(f"Deleted {cursor.rowcount} department record(s).")
    cursor.close()
    conn.close()

# --- 8. INNER JOIN ---
def display_inner_join():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT c.company_id, c.company_name, c.city, d.dept_id, d.dept_name
        FROM company c
        INNER JOIN department d ON c.company_id = d.company_id
        ORDER BY c.company_id
    """)
    rows = cursor.fetchall()
    print(f"\n{'Co.ID':<7} {'Company Name':<25} {'City':<12} {'Dept ID':<9} {'Dept Name'}")
    print("-" * 65)
    for row in rows:
        print(f"{row[0]:<7} {row[1]:<25} {row[2]:<12} {row[3]:<9} {row[4]}")
    cursor.close()
    conn.close()

# --- Menu ---
def menu():
    create_tables()
    while True:
        print("\n========== MENU ==========")
        print("1. Insert company and department records")
        print("2. Display all company records")
        print("3. Display all department records")
        print("4. Update company details")
        print("5. Update department details")
        print("6. Delete company record")
        print("7. Delete department record")
        print("8. Display company with departments (INNER JOIN)")
        print("9. Exit")
        print("==========================")

        choice = input("Enter your choice (1-9): ").strip()

        if choice == "1":
            insert_records()
        elif choice == "2":
            display_companies()
        elif choice == "3":
            display_departments()
        elif choice == "4":
            update_company()
        elif choice == "5":
            update_department()
        elif choice == "6":
            delete_company()
        elif choice == "7":
            delete_department()
        elif choice == "8":
            display_inner_join()
        elif choice == "9":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 9.")

menu()

# -------Sample Output (Choice 8 - INNER JOIN)-------
# Co.ID   Company Name              City         Dept ID   Dept Name
# -----------------------------------------------------------------
# 1       TechCorp Pvt Ltd          Mumbai       1         Engineering
# 1       TechCorp Pvt Ltd          Mumbai       2         Human Resources
# 2       Infosys Ltd               Bangalore    3         Finance
# 2       Infosys Ltd               Bangalore    4         Development
