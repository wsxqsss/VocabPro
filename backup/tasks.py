import sqlite3

STATUSES = ["Не начата", "В работе", "Выполнена"]
PRIORITIES = ["Низкий", "Средний", "Высокий"]


def add_task(title, description, deadline, priority, project_id, user_id=None):
    """Добавление новой задачи."""
    if not title:
        return "Название задачи не может быть пустым"
    if priority not in PRIORITIES:
        return "Некорректный приоритет"

    connection = sqlite3.connect("taskflow.db")
    cursor = connection.cursor()
    cursor.execute("""
        INSERT INTO tasks (title, description, deadline, priority, status,
                           user_id, project_id)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (title, description, deadline, priority, "Не начата",
          user_id, project_id))
    connection.commit()
    connection.close()
    return "Задача добавлена"


def get_all_tasks(project_id=None):
    """Возвращает задачи (все или по конкретному проекту)."""
    connection = sqlite3.connect("taskflow.db")
    cursor = connection.cursor()
    if project_id is None:
        cursor.execute("""
            SELECT id, title, description, deadline, priority, status
            FROM tasks
        """)
    else:
        cursor.execute("""
            SELECT id, title, description, deadline, priority, status
            FROM tasks WHERE project_id = ?
        """, (project_id,))
    tasks = cursor.fetchall()
    connection.close()
    return tasks


def change_status(task_id, new_status):
    """Изменение статуса задачи."""
    if new_status not in STATUSES:
        return "Некорректный статус"

    connection = sqlite3.connect("taskflow.db")
    cursor = connection.cursor()
    cursor.execute("UPDATE tasks SET status = ? WHERE id = ?",
                   (new_status, task_id))
    connection.commit()
    connection.close()
    return "Статус изменён"


def delete_task(task_id):
    """Удаление задачи."""
    connection = sqlite3.connect("taskflow.db")
    cursor = connection.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    connection.commit()
    connection.close()
    return "Задача удалена"


def search_tasks(query):
    """Поиск задач по названию."""
    if not query:
        return []
    connection = sqlite3.connect("taskflow.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, title, status FROM tasks WHERE title LIKE ?",
                   ("%" + query + "%",))
    tasks = cursor.fetchall()
    connection.close()
    return tasks

# tasks.py
def add_task():
    print("Функция добавления задачи")

def delete_task():
    print("Функция удаления задачи")

def get_tasks():
    print("Функция получения списка задач")

# tasks.py — модуль управления задачами (в памяти)
tasks = []  # список задач

def add_task(title):
    tasks.append(title)
    print("Задача добавлена:", title)

def show_tasks():
    if not tasks:
        print("Список задач пуст")
        return
    for task in tasks:
        print(task)

def delete_task(title):
    if title in tasks:
        tasks.remove(title)
        print("Задача удалена:", title)
    else:
        print("Задача не найдена:", title)

# tasks.py
tasks = []

def add_task(title):
    tasks.append(title)

def get_tasks():
    return tasks
