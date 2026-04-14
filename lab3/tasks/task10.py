"""
Задача №10: Права доступа
Проверка прав доступа к файлам.
Операции: R (чтение), W (запись), X (запуск)
"""

def check_permissions(files_permissions, requests):
    """
    files_permissions: словарь {имя_файла: множество_разрешенных_операций}
    requests: список кортежей (операция, имя_файла)
    возвращает список результатов (OK или Access denied)
    """
    results = []
    
    for operation, filename in requests:
        if filename in files_permissions and operation in files_permissions[filename]:
            results.append("OK")
        else:
            results.append("Access denied")
    
    return results


def main():
    # Пример из условия
    files_data = [
        ("helloworld.exe", {"R", "X"}),
        ("pinglog", {"W", "R"}),
        ("nya", {"R"}),
        ("goodluck", {"X", "W", "R"})
    ]
    
    files_permissions = {name: perms for name, perms in files_data}
    
    requests = [
        ("read", "nya"),
        ("write", "helloworld.exe"),
        ("execute", "nya"),
        ("read", "pinglog"),
        ("write", "pinglog")
    ]
    
    results = check_permissions(files_permissions, requests)
    
    print("Пример из условия:")
    for i, (op, file) in enumerate(requests):
        print(f"{op} {file}: {results[i]}")
    
    # Ввод от пользователя
    n = int(input("\nВведите количество файлов: "))
    files_perms = {}
    
    for i in range(n):
        entry = input(f"Файл {i+1} (имя и операции через пробел): ").split()
        filename = entry[0]
        operations = set(entry[1:])  # Остальные аргументы - операции
        files_perms[filename] = operations
    
    m = int(input("Введите количество запросов: "))
    requests_list = []
    
    for i in range(m):
        request = input(f"Запрос {i+1} (операция и файл через пробел): ").split()
        operation = request[0]
        filename = request[1]
        requests_list.append((operation, filename))
    
    results = check_permissions(files_perms, requests_list)
    
    print("\nРезультаты проверки прав доступа:")
    for i, (op, file) in enumerate(requests_list):
        print(f"{op} {file}: {results[i]}")


if __name__ == "__main__":
    main()