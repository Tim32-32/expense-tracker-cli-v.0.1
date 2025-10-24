from services.add_expense import add_expense
from services.clear_console import clear_console
from services.view_expenses import view_expenses
from test_connecting import test_connection
from services.delete_by_id import delete_expense_by_id


def main_menu():
    while True:
        print(f'----------------------------------------\n'
              f'MENU:\n'                                        #можно переделать в print(""" """)
              f'1. Посмотреть расходы\n'
              f'2. Добавить расходы\n'
              f'3. Удалить расходы\n'
              f'9. Выход\n'
              f'[0. Проверить подключение к базе данных]')

        choice = int(input("Выберите действие: "))

        if choice == 0:
            clear_console()
            test_connection()
        elif choice == 1:
            clear_console()
            view_expenses()
        elif choice == 2:
            clear_console()
            add_expense()
        elif choice == 3:
            clear_console()
            view_expenses()
            delete_expense_by_id()
        elif choice == 9:
            clear_console()
            exit()
        else:
            clear_console()
            print('Ошибка ввода, попробуйте еще раз')
            main_menu()
