"""
Задача №5: Количество слов в тексте
Определите, сколько различных слов содержится в тексте.
"""

def count_unique_words(lines):
    """
    Принимает список строк, возвращает количество различных слов в тексте.
    """
    words = set()
    
    for line in lines:
        # Разбиваем строку на слова (по пробельным символам)
        for word in line.split():
            words.add(word)
    
    return len(words)


def main():
    # Пример использования
    sample_lines = [
        "Hello world hello",
        "world python programming",
        "hello WORLD"
    ]
    result = count_unique_words(sample_lines)
    print(f"Текст: {sample_lines}")
    print(f"Количество различных слов: {result}")
    
    # Ввод от пользователя
    n = int(input("\nВведите количество строк: "))
    lines = []
    for i in range(n):
        line = input(f"Строка {i+1}: ")
        lines.append(line)
    
    print(f"Количество различных слов: {count_unique_words(lines)}")


if __name__ == "__main__":
    main()