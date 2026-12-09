import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="studentdb"
)

cursor = conn.cursor()

sql_single = "DELETE FROM studentss"
cursor.execute(sql_single)
conn.commit()




cursor.close()
conn.close()




