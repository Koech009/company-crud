import sqlite3
import pandas as pd

# connect to database
conn = sqlite3.connect('company.sqlite')
# create tables and insert data
conn.execute("""
CREATE TABLE IF NOT EXISTS employees(
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    department TEXT
)
""")
# insert data
conn.execute(
    "INSERT INTO employees (name, age, department) VALUES ('Ian', 22, 'IT')")
conn.execute(
    "INSERT INTO employees (name, age, department) VALUES ('John', 30, 'HR')")
conn.commit()

# READ/fetch data using pandas
df = pd.read_sql_query("SELECT * FROM employees;", conn)
print("READ:\n", df)

# update data
conn.execute("UPDATE employees SET age = 25 WHERE name='Ian'")
conn.commit()

df = pd.read_sql_query("SELECT * FROM employees;", conn)
print("\nAFTER UPDATE:\n", df)

# DELETE (remove data)

conn.execute("DELETE FROM employees WHERE name = 'John'")
conn.commit()

df = pd.read_sql_query("SELECT * FROM employees;", conn)
print("\nAFTER DELETE:\n", df)


# close connection
conn.close()
