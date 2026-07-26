import sqlite3

conn = sqlite3.connect('test_data/notes.db')
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS notes (
        id TEXT PRIMARY KEY,
        title TEXT,
        completed BOOLEAN
    )
""")

conn.commit()
conn.close()
print("notes table created (or already existed)")