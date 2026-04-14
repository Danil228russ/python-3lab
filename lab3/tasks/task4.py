"""
Задача №4: Встречалось ли число раньше
Во входной строке записана последовательность чисел через пробел.
Для каждого числа выведите YES, если это число ранее встречалось,
или NO, если не встречалось.
"""

def check_occurrences(numbers):
    """
    Для каждого числа возвращает список строк YES/NO в зависимости от того,
    встречалось ли число ранее.
    """
    seen = set()
    results = []
    
    for num in numbers:
        if num in seen:
            results.append("YES")
        else:
            results.append("NO")
            seen.add(num)
    
    return results


def main():
    # Пример использования
    numbers = [1, 2, 3, 2, 1, 4, 2, 5]
    results = check_occurrences(numbers)
    print(f"Последовательность: {numbers}")
    for num, res in zip(numbers, results):
        print(f"{num}: {res}")
    
    # Ввод от пользователя
    user_input = input("\nВведите числа через пробел: ")
    user_numbers = list(map(int, user_input.split()))
    print("\nРезультаты:")
    for num, res in zip(user_numbers, check_occurrences(user_numbers)):
        print(res)


if __name__ == "__main__":
    main()