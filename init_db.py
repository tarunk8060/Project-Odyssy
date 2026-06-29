import sqlite3

conn = sqlite3.connect("movie.db")
cursor = conn.cursor()

cursor.execute("""
              CREATE TABLE movies (
    id TEXT PRIMARY KEY,
    Name TEXT,
    Language TEXT,
    Price INTEGER,
    Seats_available INTEGER,
    Screen_no TEXT
)
""")

conn.commit()
conn.close()

print("Database created")