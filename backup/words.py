# Модуль управления словарём
import sqlite3
from database import DB_NAME


def add_word(word, translation, transcription="", example=""):
    # Добавление слова в базу данных
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO words (word, translation, transcription, example) VALUES (?, ?, ?, ?)",
        (word, translation, transcription, example)
    )
    conn.commit()
    conn.close()
    return "Слово добавлено"

def get_all_words():
    # Получение всех слов словаря
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM words")
    rows = cursor.fetchall()
    conn.close()
    return rows

def search_word(query):
    # Поиск слова по началу названия
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM words WHERE word LIKE ?", (query + "%",))
    rows = cursor.fetchall()
    conn.close()
    return rows

print("Модуль словаря подключен")

def add_word():
    pass

def delete_word():
    pass

def search_word():
    pass
# words.py — добавление и получение слов
from database import connection, cursor

def add_word(word, translation, difficulty=1):
    cursor.execute(
        "INSERT INTO words (word, translation, difficulty) VALUES (?, ?, ?)",
        (word, translation, difficulty)
    )
    connection.commit()
    print(f"Слово добавлено: {word} → {translation}")

words_list = []

def add_word(word):
    words_list.append(word)

def show_words():
    for word in word:        #  ОШИБКА: word вместо words_list
        print(word)

def get_random_word():
    cursor.execute("SELECT word, translation FROM words ORDER BY RANDOM() LIMIT 1")
    result = cursor.fetchone()
    return result  # (word, translation) или None

# words.py — версия С ОШИБКОЙ (для задания 3)
from database import connection, cursor


