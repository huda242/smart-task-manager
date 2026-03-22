import sqlite3

conn = sqlite3.connect('tasks.db')

conn.execute('''
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT,
    deadline TEXT,
    priority TEXT,
    status TEXT DEFAULT "Pending"
)
''')

conn.close()
print("Database created successfully!")