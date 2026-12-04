import sqlite3
import hashlib


def hash_password(password):
    """Хеширует пароль для безопасного хранения."""
    return hashlib.sha256(password.encode()).hexdigest()


def register(login, password):
    """Регистрация нового пользователя."""
    if not login or not password:
        return "Логин и пароль не могут быть пустыми"

    connection = sqlite3.connect("taskflow.db")
    cursor = connection.cursor()

    cursor.execute("SELECT id FROM users WHERE login = ?", (login,))
    if cursor.fetchone():
        connection.close()
        return "Такой пользователь уже существует"

    cursor.execute(
        "INSERT INTO users (login, password, role) VALUES (?, ?, ?)",
        (login, hash_password(password), "user")
    )
    connection.commit()
    connection.close()
    return "Пользователь зарегистрирован"


def login_user(login, password):
    """Авторизация пользователя. Возвращает данные или None."""
    if not login or not password:
        return None

    connection = sqlite3.connect("taskflow.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id, login, role FROM users WHERE login = ? AND password = ?",
        (login, hash_password(password))
    )
    user = cursor.fetchone()
    connection.close()
    return user

# auth.py
def login():
    print("Функция авторизации")

def logout():
    print("Функция выхода")

def register():
    print("Функция регистрации")
