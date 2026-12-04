# Модуль тренировки слов
import random
from database import DB_NAME
import sqlite3

def get_random_word():
    # Выбор случайного слова из словаря
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id, word, translation FROM words ORDER BY RANDOM() LIMIT 1")
    row = cursor.fetchone()
    conn.close()
    return row

def get_answer_options(correct):
    # Генерация четырёх вариантов ответа: один верный и три случайных
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT translation FROM words ORDER BY RANDOM() LIMIT 3")
    options = [r[0] for r in cursor.fetchall()]
    conn.close()
    options.append(correct)
    random.shuffle(options)
    return options

def check_answer(chosen, correct):
    # Проверка ответа пользователя
    return chosen == correct

print("Модуль тренировки подключен")

def get_random_word():
    pass

def get_answer_options():
    pass

def check_answer():
    pass

# trainer.py — тренировка: вопрос и варианты ответов
import random
from words import get_all_words, get_random_word

def generate_options(correct_translation):
    all_words = get_all_words()
    if len(all_words) < 3:
        # Если слов мало, просто вернём правильный вариант и заглушки
        return [correct_translation, "вариант 2", "вариант 3", "вариант 4"]

    # Собираем все переводы
    translations = [t for _, t in all_words]
    options = [correct_translation]
    # Добавляем 3 случайных других перевода
    while len(options) < 4:
        opt = random.choice(translations)
        if opt not in options:
            options.append(opt)

    random.shuffle(options)
    return options

def start_training():
    word_data = get_random_word()
    if not word_data:
        print("Словарь пуст. Сначала добавьте слова.")
        return None, None, None

    word, correct_translation = word_data
    options = generate_options(correct_translation)
    return word, correct_translation, options
