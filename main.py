try:
    with open('input.txt', 'r', encoding='utf-8') as file:
        lines = file.readlines()

    lines_count = len(lines)

    words_count = 0
    for line in lines:
        words = line.split()
        words_count += len(words)


    with open('statistics.txt', 'w', encoding='utf-8') as out_file:
        out_file.write(f"Количество строк: {lines_count}\n")
        out_file.write(f"Количество слов: {words_count}\n")

    print("Готово. Результаты записаны в файл statistics.txt")

except FileNotFoundError:
    print("Ошибка: Файл 'input.txt' не найден!")