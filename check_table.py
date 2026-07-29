import sqlite3

conn = sqlite3.connect("database/attendance.db")
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(attendance)")

for col in cursor.fetchall():
    print(col)

conn.close()
