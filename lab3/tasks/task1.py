"""
Задача №1: Количество различных чисел
Дан список чисел. Определите, сколько в нем встречается различных чисел.
"""

def count_distinct_numbers(numbers):
    """
    Возвращает количество различных чисел в списке.
    """
    return len(set(numbers))


def main():
    # Пример использования
    numbers = [1, 2, 3, 2, 1, 4, 5, 3]
    result = count_distinct_numbers(numbers)
    print(f"Список: {numbers}")
    print(f"Количество различных чисел: {result}")
    
    # Ввод от пользователя
    user_input = input("\nВведите числа через пробел: ")
    user_numbers = list(map(int, user_input.split()))
    print(f"Количество различных чисел: {count_distinct_numbers(user_numbers)}")


if __name__ == "__main__":
    main()