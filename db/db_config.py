import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",  # или другой пользователь
        password="323323",
        database="expenses"
    )
