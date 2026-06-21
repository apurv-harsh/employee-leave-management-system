import sqlite3

conn = sqlite3.connect("leave_management.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    emp_id INTEGER PRIMARY KEY,
    fname TEXT NOT NULL,
    lname TEXT NOT NULL,
    dept TEXT NOT NULL,
    salary INTEGER NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS leaves (
    leave_id INTEGER PRIMARY KEY,
    emp_id INTEGER NOT NULL,
    start_date TEXT NOT NULL,
    end_date TEXT NOT NULL,
    reason TEXT NOT NULL,
    status TEXT NOT NULL,
    FOREIGN KEY(emp_id) REFERENCES employees(emp_id)
)
""")

conn.commit()
conn.close()