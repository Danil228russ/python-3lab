"""
Задача №3: Пересечение множеств
Даны два списка чисел. Найдите все числа, которые входят как в первый,
так и во второй список и выведите их в порядке возрастания.
"""

def get_sorted_intersection(list1, list2):
    """
    Возвращает отсортированный список чисел, присутствующих в обоих списках.
    """
    return sorted(set(list1) & set(list2))


def main():
    # Пример использования
    list1 = [5, 3, 8, 1, 9, 2]
    list2 = [4, 2, 9, 7, 1, 6]
    result = get_sorted_intersection(list1, list2)
    print(f"Первый список: {list1}")
    print(f"Второй список: {list2}")
    print(f"Пересечение (в порядке возрастания): {result}")
    
    # Ввод от пользователя
    input1 = input("\nВведите числа первого списка через пробел: ")
    input2 = input("Введите числа второго списка через пробел: ")
    nums1 = list(map(int, input1.split()))
    nums2 = list(map(int, input2.split()))
    print(f"Пересечение: {get_sorted_intersection(nums1, nums2)}")


if __name__ == "__main__":
    main()