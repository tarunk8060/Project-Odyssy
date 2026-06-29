import sqlite3

conn = sqlite3.connect("movie.db")
cursor = conn.cursor()

movies = [
    ('MOV001', 'Leo','Tamil', 150,90, 'A1'),
    ('MOV002', 'Vikram', 'Tamil', 200, 130, 'P[XL]'),
    ('MOV003', 'I', 'Hindi', 250, 100, 'A3'),
    ('MOV004', 'Karuppu', 'Telugu', 200, 1540, 'DOLBY VISION'),
    ('MOV005', 'Odyssey', 'English', 550, 180, 'IMAX')
]

cursor.executemany("""
INSERT INTO movies(id, name, language, price, seats_available, screen_no)
VALUES (?, ?, ?, ?, ?, ?)
""", movies)

conn.commit()
conn.close()

print("Movies inserted")