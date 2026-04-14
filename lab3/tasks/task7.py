"""
Задача №7: Номер появления слова
Для каждого слова подсчитайте, сколько раз оно встречалось в тексте ранее.
"""

def get_word_appearance_numbers(text):
    """
    Возвращает список чисел - сколько раз каждое слово встречалось ранее.
    """
    words = text.split()
    word_count = {}
    results = []
    
    for word in words:
        # Сколько раз слово встречалось ранее
        count = word_count.get(word, 0)
        results.append(count)
        word_count[word] = count + 1
    
    return results


def main():
    # Пример использования
    text = "one two one three two one"
    results = get_word_appearance_numbers(text)
    print(f"Текст: {text}")
    print(f"Слова: {text.split()}")
    print(f"Номера появлений (сколько раз встречалось ранее): {results}")
    
    # Ввод от пользователя
    user_text = input("\nВведите текст: ")
    user_results = get_word_appearance_numbers(user_text)
    print(f"Результаты: {user_results}")


if __name__ == "__main__":
    main()