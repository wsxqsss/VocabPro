# file_manager.py — работа с файлом экспорта слов
try:
    file = open("words.txt", "r")
    content = file.read()
    print("Файл прочитан")
    file.close()
except FileNotFoundError:
    print("Файл не найден")

# А это уже полезная функция для словаря: сохранение слов в файл
def export_words(words):
    try:
        with open("words.txt", "w", encoding="utf-8") as file:
            for word, translation in words:
                file.write(f"{word} — {translation}\n")
        print("Слова сохранены в файл words.txt")
    except OSError:
        print("Ошибка записи в файл")
