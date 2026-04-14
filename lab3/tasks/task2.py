"""
Задача №2: Количество совпадающих чисел
Даны два списка чисел. Посчитайте, сколько чисел содержится одновременно
как в первом списке, так и во втором.
"""

def count_common_numbers(list1, list2):
    """
    Возвращает количество чисел, которые есть в обоих списках.
    """
    return len(set(list1) & set(list2))


def main():
    # Пример использования
    list1 = [1, 2, 3, 4, 5]
    list2 = [3, 4, 5, 6, 7]
    result = count_common_numbers(list1, list2)
    print(f"Первый список: {list1}")
    print(f"Второй список: {list2}")
    print(f"Количество совпадающих чисел: {result}")
    
    # Ввод от пользователя
    input1 = input("\nВведите числа первого списка через пробел: ")
    input2 = input("Введите числа второго списка через пробел: ")
    nums1 = list(map(int, input1.split()))
    nums2 = list(map(int, input2.split()))
    print(f"Количество совпадающих чисел: {count_common_numbers(nums1, nums2)}")


if __name__ == "__main__":
    main()