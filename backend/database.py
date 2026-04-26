# database.py
import mysql.connector

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Hamdan_2310",
        database="loadbalancer"
    )

def insert_metrics(data):
    conn = connect_db()
    cursor = conn.cursor()

    query = "INSERT INTO metrics (timestamp, cpu, memory) VALUES (%s, %s, %s)"
    values = (data["timestamp"], data["cpu"], data["memory"])

    cursor.execute(query, values)
    conn.commit()
    conn.close()
