import sqlite3


def create_project(name, description=""):
    """Создание нового проекта."""
    if not name:
        return "Название проекта не может быть пустым"

    connection = sqlite3.connect("taskflow.db")
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO projects (project_name, description) VALUES (?, ?)",
        (name, description)
    )
    connection.commit()
    connection.close()
    return "Проект создан"


def get_all_projects():
    """Возвращает список всех проектов."""
    connection = sqlite3.connect("taskflow.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, project_name, description FROM projects")
    projects = cursor.fetchall()
    connection.close()
    return projects


def delete_project(project_id):
    """Удаление проекта и его задач."""
    connection = sqlite3.connect("taskflow.db")
    cursor = connection.cursor()
    cursor.execute("DELETE FROM tasks WHERE project_id = ?", (project_id,))
    cursor.execute("DELETE FROM projects WHERE id = ?", (project_id,))
    connection.commit()
    connection.close()
    return "Проект удалён"

# projects.py
def create_project():
    print("Функция создания проекта")

def delete_project():
    print("Функция удаления проекта")

def get_projects():
    print("Функция получения списка проектов")
