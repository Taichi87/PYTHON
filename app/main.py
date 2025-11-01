import mysql.connector

conn = mysql.connector.connect(
    host="db",
    user="appuser",
    password="apppass",
    database="sampledb",
)
cur = conn.cursor()
cur.execute("SELECT 1;")
print(cur.fetchone())

cur.close()
conn.close()