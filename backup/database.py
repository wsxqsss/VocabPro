# database.py
import sqlite3

DB_NAME = "vocab.db"
connection = sqlite3.connect(DB_NAME)
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS words (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    word TEXT NOT NULL,
    translation TEXT NOT NULL
)
""")
connection.commit()

# database.py — подключение с обработкой ошибок
import sqlite3

try:
    connection = sqlite3.connect("vocab.db")
    cursor = connection.cursor()
    print("База данных подключена")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS words (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        word TEXT NOT NULL,
        translation TEXT NOT NULL
    )
    """)
    connection.commit()

except sqlite3.Error:
    print("Ошибка подключения базы данных")
