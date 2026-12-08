import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
from validators import validate_task_data


class TestValidateTaskData(unittest.TestCase):
    def test_typical_title_and_date(self):
        self.assertIsNone(validate_task_data("Подготовить проект", "30.11.2026"))

    def test_title_with_surrounding_spaces(self):
        self.assertIsNone(validate_task_data("  Учёба  ", ""))

    def test_optional_date_can_be_empty(self):
        self.assertIsNone(validate_task_data("Купить тетради", ""))

    def test_optional_date_can_contain_spaces(self):
        self.assertIsNone(validate_task_data("Купить тетради", "   "))

    def test_leap_day_is_valid(self):
        self.assertIsNone(validate_task_data("Проверить календарь", "29.02.2024"))

    def test_empty_title_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "не может быть пустым"):
            validate_task_data("", "")

    def test_whitespace_title_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "не может быть пустым"):
            validate_task_data("   ", "")

    def test_title_wrong_type_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "должно быть текстом"):
            validate_task_data(123, "")

    def test_date_wrong_type_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "должна быть текстом"):
            validate_task_data("Задача", None)

    def test_date_wrong_format_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Неверная дата"):
            validate_task_data("Задача", "2026-11-30")

    def test_impossible_date_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Неверная дата"):
            validate_task_data("Задача", "31.02.2026")

    def test_date_with_extra_characters_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_task_data("Задача", "30.11.2026abc")


if __name__ == "__main__":
    unittest.main()
