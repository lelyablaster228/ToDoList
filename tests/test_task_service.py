import os
import sys
import tempfile
import unittest

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "src")
    )
)

from storage import TaskStorage
from task_service import TaskService

class TestTaskService(unittest.TestCase):

    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(
            suffix=".db",
            delete=False
        )
        self.temp_file.close()

        self.storage = TaskStorage(self.temp_file.name)
        self.service = TaskService(self.storage)

    def tearDown(self):
        os.remove(self.temp_file.name)

    def test_add_task(self):
        self.service.add_task(
            "Подготовить проект",
            "Написать программу",
            "30.11.2026"
        )

        tasks = self.service.get_all_tasks()

        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Подготовить проект")

    def test_empty_title(self):
        with self.assertRaises(ValueError):
            self.service.add_task(
                "",
                "Описание",
                "30.11.2026"
            )

    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            self.service.add_task(
                "Подготовить проект",
                "Описание",
                "2026-11-30"
            )

    def test_edit_task(self):
        self.service.add_task(
            "Старая задача",
            "",
            ""
        )

        task = self.service.get_all_tasks()[0]

        self.service.edit_task(
            task.id,
            "Новая задача",
            "Новое описание",
            "30.11.2026",
            0
        )

        updated_task = self.service.get_all_tasks()[0]

        self.assertEqual(updated_task.title, "Новая задача")

    def test_change_status(self):
        self.service.add_task("Задача", "", "")

        task = self.service.get_all_tasks()[0]

        self.service.change_status(task.id, 1)

        updated_task = self.service.get_all_tasks()[0]

        self.assertEqual(updated_task.is_completed, 1)

    def test_delete_task(self):
        self.service.add_task("Задача", "", "")

        task = self.service.get_all_tasks()[0]

        self.service.delete_task(task.id)

        self.assertEqual(
            len(self.service.get_all_tasks()),
            0
        )

if __name__ == "__main__":
    unittest.main()
