import sqlite3
from datetime import datetime

DB = "database/attendance.db"

def check_in(name):

    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    today = datetime.now().strftime("%Y-%m-%d")
    now = datetime.now().strftime("%H:%M:%S")

    cursor.execute(
        "SELECT * FROM attendance WHERE employee_name=? AND date=?",
        (name, today)
    )

    row = cursor.fetchone()

    if row is None:

        cursor.execute(
            """
            INSERT INTO attendance
            (employee_name,date,check_in,check_out,hours)
            VALUES(?,?,?,?,?)
            """,
            (name, today, now, "", 0)
        )

        conn.commit()
        print(name, "Checked In")

    conn.close()


def check_out(name):

    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    today = datetime.now().strftime("%Y-%m-%d")
    now = datetime.now().strftime("%H:%M:%S")

    cursor.execute(
        """
        SELECT check_in
        FROM attendance
        WHERE employee_name=? AND date=?
        """,
        (name, today)
    )

    row = cursor.fetchone()

    if row:

        checkin = datetime.strptime(row[0], "%H:%M:%S")
        checkout = datetime.strptime(now, "%H:%M:%S")

        hours = round(
            (checkout - checkin).total_seconds()/3600,
            2
        )

        cursor.execute(
            """
            UPDATE attendance
            SET check_out=?, hours=?
            WHERE employee_name=? AND date=?
            """,
            (now, hours, name, today)
        )

        conn.commit()

        print(name, "Checked Out")

    conn.close()