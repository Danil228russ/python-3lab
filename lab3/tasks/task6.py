"""
Задача №6: Однофамильцы
Вычислить количество фамилий, которые совпадают с другими (количество однофамильцев).
"""

def count_namesakes(surnames):
    """
    Возвращает количество однофамильцев в организации.
    Однофамилец - человек, чья фамилия встречается более одного раза.
    """
    from collections import Counter
    
    surname_counts = Counter(surnames)
    
    # Суммируем количество людей с фамилиями, встречающимися более одного раза
    total_namesakes = sum(count for count in surname_counts.values() if count > 1)
    
    return total_namesakes


def main():
    # Пример 1 из условия
    surnames1 = ["Иванов", "Петров", "Сидоров", "Петров", "Иванов", "Петров", "Сидоров"]
    result1 = count_namesakes(surnames1)
    print(f"Пример 1 - Фамилии: {surnames1}")
    print(f"Количество однофамильцев: {result1}")
    
    # Пример 2 из условия
    surnames2 = ["Иванов", "Петров", "Сидоров"]
    result2 = count_namesakes(surnames2)
    print(f"\nПример 2 - Фамилии: {surnames2}")
    print(f"Количество однофамильцев: {result2}")
    
    # Ввод от пользователя
    n = int(input("\nВведите количество сотрудников: "))
    surnames = []
    for i in range(n):
        surname = input(f"Фамилия {i+1}: ")
        surnames.append(surname)
    
    print(f"Количество однофамильцев: {count_namesakes(surnames)}")


if __name__ == "__main__":
    main()