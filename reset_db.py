import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS bookings")

cursor.execute("""
CREATE TABLE bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    room TEXT,
    checkin TEXT,
    checkout TEXT,
    bill REAL
)
""")

conn.commit()
conn.close()

print("Database fixed successfully ✅")