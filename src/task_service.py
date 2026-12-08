from models import Task
from validators import validate_task_data

class TaskService:
    """Класс для управления задачами."""

    def __init__(self, storage):
        self.storage = storage

    def add_task(self, title, description, date):
        """Проверяет данные и добавляет задачу."""

        validate_task_data(title, date)

        task = Task(
            id=None,
            title=title.strip(),
            description=description.strip(),
            date=date.strip(),
            is_completed=0
        )

        self.storage.add_task(task)

    def get_all_tasks(self):
        """Возвращает все задачи."""

        return self.storage.get_all_tasks()

    def edit_task(self, task_id, title, description, date, status):
        """Проверяет данные и сохраняет изменения."""

        validate_task_data(title, date)

        task = Task(
            id=task_id,
            title=title.strip(),
            description=description.strip(),
            date=date.strip(),
            is_completed=status
        )

        self.storage.update_task(task)

    def delete_task(self, task_id):
        """Удаляет задачу."""

        self.storage.delete_task(task_id)

    def change_status(self, task_id, status):
        """Изменяет состояние выполнения задачи."""

        self.storage.update_status(task_id, status)
