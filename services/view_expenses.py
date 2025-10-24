from db.db_config import get_connection

def view_expenses():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses ORDER BY date DESC")

    # Получаем названия столбцов
    columns = [desc[0] for desc in cursor.description]
    rows = cursor.fetchall()

    if not rows:
        print("Таблица пуста — расходов пока нет.")
    else:
        # Определяем ширину каждого столбца
        col_widths = []
        for i in range(len(columns)):
            max_cell_width = max(len(str(row[i])) for row in rows) if rows else 0
            col_widths.append(max(len(columns[i]), max_cell_width) + 2)  # +2 для отступа

        # Выводим заголовки
        header = " | ".join(columns[i].ljust(col_widths[i]) for i in range(len(columns)))
        print(header)
        print("-" * len(header))

        # Выводим строки
        for row in rows:
            line = " | ".join(str(row[i]).ljust(col_widths[i]) for i in range(len(row)))
            print(line)

    cursor.close()
    conn.close()