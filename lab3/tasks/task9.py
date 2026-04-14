"""
Задача №9: Выборы в США
Подведение итогов выборов: для каждого кандидата определить сумму голосов.
"""

def count_votes(records):
    """
    records: список кортежей (кандидат, голоса)
    возвращает словарь {кандидат: сумма_голосов}
    """
    votes = {}
    
    for candidate, vote_count in records:
        votes[candidate] = votes.get(candidate, 0) + vote_count
    
    return votes


def main():
    # Пример из условия
    records1 = [
        ("McCain", 16), ("McCain", 10), ("Obama", 17),
        ("McCain", 5), ("Obama", 9), ("Obama", 8), ("McCain", 113)
    ]
    results1 = count_votes(records1)
    print("Пример из условия:")
    for candidate in sorted(results1.keys()):
        print(f"{candidate} {results1[candidate]}")
    
    # Ввод от пользователя
    n = int(input("\nВведите количество записей: "))
    records = []
    for i in range(n):
        entry = input(f"Запись {i+1} (кандидат и голоса через пробел): ").split()
        candidate = entry[0]
        votes = int(entry[1])
        records.append((candidate, votes))
    
    results = count_votes(records)
    print("\nИтоги выборов (в алфавитном порядке):")
    for candidate in sorted(results.keys()):
        print(f"{candidate} {results[candidate]}")


if __name__ == "__main__":
    main()