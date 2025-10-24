from db.db_config import get_connection
from datetime import date

from services.clear_console import clear_console


def add_expense():
    conn = get_connection()
    cursor = conn.cursor()

    amount = float(input("Введите сумму: "))
    category = input("Введите категорию: ")
    description = input("Введите описание: ")
    today = date.today()
    cursor.execute("INSERT INTO expenses (amount, category, description, date) VALUES (%s, %s, %s, %s)", (amount, category, description, today))

    conn.commit()
    print("Рассход успешно добавлен. Поздровляем с новыми тратами!")
    cursor.close()
    conn.close()

    c = input("Хотите вернуться в меню?[y/n]: ")
    if c.lower() == 'y':
        clear_console()

    else:
        print("Счастливого дня!")
        exit()
