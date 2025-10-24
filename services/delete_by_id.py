from db.db_config import get_connection
from services.clear_console import clear_console

def delete_expense_by_id():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        expense_id = int(input("Введите ID расхода, который хотите удалить: "))
        cursor.execute("SELECT * FROM expenses WHERE id = %s", (expense_id,))
        row = cursor.fetchone()

        if row:
            confirm = input(f"Вы уверены, что хотите удалить расход с ID {expense_id}? [y/n]: ")
            if confirm.lower() == 'y':
                cursor.execute("DELETE FROM expenses WHERE id = %s", (expense_id,))
                conn.commit()
                print(f"Расход с ID {expense_id} успешно удалён.")
            else:
                print("Удаление отменено.")
        else:
            print(f"Расход с ID {expense_id} не найден.")

    except ValueError:
        print("Неверный формат ID. Введите целое число.")
    except Exception as e:
        print(f"Ошибка при удалении: {e}")

    finally:
        cursor.close()
        conn.close()

    c = input("Хотите вернуться в меню?[y/n]: ")
    if c.lower() == 'y':
        clear_console()
    else:
        print("Счастливого дня!")
        exit()