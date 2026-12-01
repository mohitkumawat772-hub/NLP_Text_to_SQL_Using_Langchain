import sqlite3

connection = sqlite3.connect('company.db')

cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees(
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    department_id INTEGER,
    salary INTEGER
    );
    """)

cursor.execute("""
    INSERT INTO employees VALUES
    (1, 'Alice', 26,1, 35000),
    (2, 'Surya', 19,4, 10000),
    (3, 'Raj', 24,6, 12000),
    (4, 'Nikhil', 32,9, 54000),
    (5, 'Akshay', 22,8, 32000),
    (6, 'Raju', 54, 11, 84000),
    (7, 'Seema', 23,2, 40000),
    (8, 'Rahul', 29,12, 30000),
    (9, 'Ronit', 20,14, 39000),
    (10, 'Rohit', 27,15, 40000)
""")

connection.commit()
connection.close()

print("Database Created")