"""
Задача №8: Словарь синонимов
Для слова из словаря определите его синоним.
"""

def find_synonym(pairs, target):
    """
    pairs: список пар слов (синонимов)
    target: искомое слово
    возвращает синоним target
    """
    synonym_dict = {}
    
    for word1, word2 in pairs:
        synonym_dict[word1] = word2
        synonym_dict[word2] = word1
    
    return synonym_dict.get(target, "Слово не найдено в словаре")


def main():
    # Пример 1 из условия
    pairs1 = [("Hello", "Hi"), ("Bye", "Goodbye"), ("List", "Array")]
    target1 = "Goodbye"
    result1 = find_synonym(pairs1, target1)
    print(f"Словарь: {pairs1}")
    print(f"Ищем синоним для '{target1}' -> '{result1}'")
    
    # Пример 2
    pairs2 = [("beep", "Car")]
    target2 = "Car"
    result2 = find_synonym(pairs2, target2)
    print(f"\nСловарь: {pairs2}")
    print(f"Ищем синоним для '{target2}' -> '{result2}'")
    
    # Ввод от пользователя
    n = int(input("\nВведите количество пар синонимов: "))
    pairs = []
    for i in range(n):
        word1, word2 = input(f"Пара {i+1} (два слова через пробел): ").split()
        pairs.append((word1, word2))
    
    target = input("Введите слово для поиска синонима: ")
    result = find_synonym(pairs, target)
    print(f"Синоним: {result}")


if __name__ == "__main__":
    main()