import sqlite3

conn=sqlite3.connect("database/history.db")

cursor=conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS history(
id INTEGER PRIMARY KEY AUTOINCREMENT,
password TEXT,
score INTEGER,
strength TEXT,
date TEXT
)
""")

conn.commit()