from db.db_config import get_connection

def test_connection():
    try:
        conn = get_connection()
        print("Успешное подключение к базе данных!")
        conn.close()
    except Exception as e:
        print("Ошибка подключения:", e)