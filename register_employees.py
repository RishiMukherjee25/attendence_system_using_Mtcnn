import os
import sqlite3

conn = sqlite3.connect("database/attendance.db")
cursor = conn.cursor()

dataset_path = "dataset"

for person in os.listdir(dataset_path):

    person_path = os.path.join(dataset_path, person)

    if os.path.isdir(person_path):

        cursor.execute(
            "INSERT OR IGNORE INTO employees(name) VALUES(?)",
            (person,)
        )

        print(person, "registered")

conn.commit()
conn.close()

print("All employees registered successfully.")