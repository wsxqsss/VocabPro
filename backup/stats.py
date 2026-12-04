# Модуль статистики
from database import DB_NAME

import sqlite3

def get_statistics():
    # Подсчёт общего количества слов в словаре
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM words")
    total = cursor.fetchone()[0]
    conn.close()
    return f"Всего слов в словаре: {total}"

print("Модуль статистики подключен")

def get_word_count():
    pass

def save_result():
    pass

def get_statistics():
    pass
