# exceptions_demo.py — демонстрация обработки исключений

# 1. Деление на ноль
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Ошибка: деление на ноль")

# 2. Преобразование типов
try:
    number = int(input("Введите число: "))
except ValueError:
    print("Ошибка: введено не число")
