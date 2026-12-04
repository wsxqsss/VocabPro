import sqlite3


def project_report(project_id):
    """Формирует отчёт по проекту: всего задач и сколько выполнено."""
    connection = sqlite3.connect("taskflow.db")
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE project_id = ?",
                   (project_id,))
    total = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE project_id = ? AND status = ?",
        (project_id, "Выполнена"))
    done = cursor.fetchone()[0]

    connection.close()

    if total == 0:
        return "В проекте нет задач"
    percent = round(done / total * 100)
    return f"Отчёт по проекту: всего задач — {total}, выполнено — {done} ({percent}%)"

# reports.py
def generate_report():
    print("Функция генерации отчета")

def export_report():
    print("Функция экспорта отчета")

def get_statistics():
    print("Функция получения статистики")
