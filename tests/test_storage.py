import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
from storage import TaskStorage
from task_service import TaskService


class TestTaskPersistence(unittest.TestCase):
    def setUp(self):
        handle = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
        self.database_path = handle.name
        handle.close()
        self.storage = TaskStorage(self.database_path)
        self.service = TaskService(self.storage)

    def tearDown(self):
        if os.path.exists(self.database_path):
            os.remove(self.database_path)

    def test_multiple_tasks_are_returned_newest_first(self):
        self.service.add_task("Первая", "", "")
        self.service.add_task("Вторая", "", "")
        tasks = self.service.get_all_tasks()
        self.assertEqual([task.title for task in tasks], ["Вторая", "Первая"])

    def test_description_and_date_are_saved(self):
        self.service.add_task("Задача", "Подробности", "01.12.2026")
        task = self.service.get_all_tasks()[0]
        self.assertEqual(task.description, "Подробности")
        self.assertEqual(task.date, "01.12.2026")

    def test_status_is_saved(self):
        self.service.add_task("Задача", "", "")
        task = self.service.get_all_tasks()[0]
        self.service.change_status(task.id, 1)
        self.assertEqual(self.service.get_all_tasks()[0].is_completed, 1)

    def test_empty_database_returns_empty_list(self):
        self.assertEqual(self.service.get_all_tasks(), [])


if __name__ == "__main__":
    unittest.main()
