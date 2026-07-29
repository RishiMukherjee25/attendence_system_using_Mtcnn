import sqlite3
import pandas as pd


conn=sqlite3.connect("database/attendance.db")


df=pd.read_sql_query(
"SELECT * FROM attendance",
conn
)


df.to_csv(
"attendance_report.csv",
index=False
)


print("CSV Created")