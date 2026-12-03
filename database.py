import sqlite3

conn = sqlite3.connect("company.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees(
    id INTEGER,
    name TEXT,
    salary INTEGER
)
""")

conn.commit()
conn.close()