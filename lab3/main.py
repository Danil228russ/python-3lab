
"""

"""

import sys
from tasks import task1, task2, task3, task4, task5, task6, task7, task8, task9, task10


def show_menu():
    """Отображает меню выбора задачи"""
    print("\n" + "="*50)
    print("ЛАБОРАТОРНАЯ РАБОТА №3")
    print("Множества и словари")
    print("="*50)
    print("Выберите задачу:")
    print("  1. Количество различных чисел")
    print("  2. Количество совпадающих чисел")
    print("  3. Пересечение множеств")
    print("  4. Встречалось ли число раньше")
    print("  5. Количество слов в тексте")
    print("  6. Однофамильцы")
    print("  7. Номер появления слова")
    print("  8. Словарь синонимов")
    print("  9. Выборы в США")
    print(" 10. Права доступа")
    print("  0. Выход")
    print("-"*50)


def run_task(choice):
    """Запускает выбранную задачу"""
    tasks = {
        1: task1,
        2: task2,
        3: task3,
        4: task4,
        5: task5,
        6: task6,
        7: task7,
        8: task8,
        9: task9,
        10: task10,
    }
    
    if choice in tasks:
        print("\n" + "="*50)
        print(f"ЗАПУСК ЗАДАЧИ №{choice}")
        print("="*50)
        tasks[choice].main()
    else:
        print("Неверный выбор!")


def main():
    """Главная функция"""
    while True:
        show_menu()
        try:
            choice = int(input("Ваш выбор: "))
            if choice == 0:
                print("До свидания!")
                sys.exit(0)
            run_task(choice)
            input("\nНажмите Enter для продолжения...")
        except ValueError:
            print("Пожалуйста, введите число!")
        except KeyboardInterrupt:
            print("\nДо свидания!")
            sys.exit(0)


if __name__ == "__main__":
    main()