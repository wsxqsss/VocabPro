# tests/test_validator.py
import unittest
from validator import validate_input

class TestValidator(unittest.TestCase):

 # validator.py
    def validate_input(text):
        if text == "" or text.strip() == "":
            print("Ошибка: пустой ввод")
            return False
        else:
            print("Данные корректны")
            return True



