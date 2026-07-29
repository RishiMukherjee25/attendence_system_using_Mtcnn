from flask import Flask,render_template
import sqlite3
from datetime import datetime

app=Flask(__name__)


@app.route("/")
def home():

    conn=sqlite3.connect("database/attendance.db")
    cursor=conn.cursor()


    cursor.execute("SELECT * FROM attendance")
    data=cursor.fetchall()


    cursor.execute("SELECT COUNT(*) FROM employees")
    total=cursor.fetchone()[0]


    today=datetime.now().strftime("%Y-%m-%d")


    cursor.execute(
        """
        SELECT COUNT(*)
        FROM attendance
        WHERE date=?
        """,
        (today,)
    )

    present=cursor.fetchone()[0]


    absent=total-present


    conn.close()


    return render_template(
        "index.html",
        data=data,
        total=total,
        present=present,
        absent=absent
    )


app.run(debug=True)