import sqlite3
from contextlib import contextmanager

from models import Task

class TaskStorage:
    """Класс для работы с базой данных SQLite."""

    def __init__(self, database_name="tasks.db"):
        self.database_name = database_name
        self.create_table()

    @contextmanager
    def get_connection(self):
        connection = sqlite3.connect(self.database_name)
        try:
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    def create_table(self):
        with self.get_connection() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT,
                    date TEXT,
                    isCompleted INTEGER DEFAULT 0
                )
            """)

    def add_task(self, task: Task):
        with self.get_connection() as connection:
            connection.execute("""
                INSERT INTO tasks
                (title, description, date, isCompleted)
                VALUES (?, ?, ?, ?)
            """, (
                task.title,
                task.description,
                task.date,
                task.is_completed
            ))

    def get_all_tasks(self):
        with self.get_connection() as connection:
            cursor = connection.execute("""
                SELECT id, title, description, date, isCompleted
                FROM tasks
                ORDER BY id DESC
            """)
            rows = cursor.fetchall()

        return [
            Task(
                id=row[0],
                title=row[1],
                description=row[2] or "",
                date=row[3] or "",
                is_completed=row[4]
            )
            for row in rows
        ]

    def update_task(self, task: Task):
        with self.get_connection() as connection:
            connection.execute("""
                UPDATE tasks
                SET title = ?,
                    description = ?,
                    date = ?,
                    isCompleted = ?
                WHERE id = ?
            """, (
                task.title,
                task.description,
                task.date,
                task.is_completed,
                task.id
            ))

    def delete_task(self, task_id: int):
        with self.get_connection() as connection:
            connection.execute(
                "DELETE FROM tasks WHERE id = ?",
                (task_id,)
            )

    def update_status(self, task_id: int, status: int):
        with self.get_connection() as connection:
            connection.execute("""
                UPDATE tasks
                SET isCompleted = ?
                WHERE id = ?
            """, (status, task_id))