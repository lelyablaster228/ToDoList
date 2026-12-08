import tkinter as tk
from tkinter import ttk, messagebox

from storage import TaskStorage
from task_service import TaskService

class TodoApp:
    """Графический интерфейс приложения «Список задач»."""

    def __init__(self, root):
        self.root = root
        self.root.title("Список задач")
        self.root.geometry("800x550")
        self.root.minsize(650, 450)

        self.storage = TaskStorage()
        self.service = TaskService(self.storage)

        self.selected_task_id = None

        self.create_widgets()
        self.refresh_tasks()

    def create_widgets(self):
        """Создаёт элементы интерфейса."""

        title_label = ttk.Label(
            self.root,
            text="Список задач",
            font=("Arial", 20, "bold")
        )
        title_label.pack(pady=10)

        form = ttk.LabelFrame(
            self.root,
            text="Информация о задаче",
            padding=10
        )
        form.pack(fill="x", padx=15, pady=5)

        ttk.Label(form, text="Название:").grid(
            row=0, column=0, sticky="w", pady=5
        )

        self.title_entry = ttk.Entry(form, width=55)
        self.title_entry.grid(
            row=0, column=1, sticky="ew", pady=5
        )

        ttk.Label(form, text="Описание:").grid(
            row=1, column=0, sticky="w", pady=5
        )

        self.description_entry = ttk.Entry(form, width=55)
        self.description_entry.grid(
            row=1, column=1, sticky="ew", pady=5
        )

        ttk.Label(form, text="Дата (ДД.ММ.ГГГГ):").grid(
            row=2, column=0, sticky="w", pady=5
        )

        self.date_entry = ttk.Entry(form, width=55)
        self.date_entry.grid(
            row=2, column=1, sticky="ew", pady=5
        )

        form.columnconfigure(1, weight=1)

        buttons = ttk.Frame(self.root)
        buttons.pack(fill="x", padx=15, pady=10)

        ttk.Button(
            buttons,
            text="Добавить",
            command=self.add_task
        ).pack(side="left", padx=5)

        ttk.Button(
            buttons,
            text="Сохранить изменения",
            command=self.edit_task
        ).pack(side="left", padx=5)

        ttk.Button(
            buttons,
            text="Удалить",
            command=self.delete_task
        ).pack(side="left", padx=5)

        ttk.Button(
            buttons,
            text="Выполнено / Не выполнено",
            command=self.toggle_status
        ).pack(side="left", padx=5)

        list_frame = ttk.LabelFrame(
            self.root,
            text="Мои задачи",
            padding=10
        )
        list_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=5
        )

        columns = ("id", "title", "date", "status")

        self.task_tree = ttk.Treeview(
            list_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        self.task_tree.heading("id", text="№")
        self.task_tree.heading("title", text="Название")
        self.task_tree.heading("date", text="Дата")
        self.task_tree.heading("status", text="Статус")

        self.task_tree.column("id", width=45, anchor="center")
        self.task_tree.column("title", width=350)
        self.task_tree.column("date", width=120, anchor="center")
        self.task_tree.column("status", width=130, anchor="center")

        scrollbar = ttk.Scrollbar(
            list_frame,
            orient="vertical",
            command=self.task_tree.yview
        )

        self.task_tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.task_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.task_tree.bind(
            "<<TreeviewSelect>>",
            self.select_task
        )

    def refresh_tasks(self):
        """Обновляет отображение списка задач."""

        for item in self.task_tree.get_children():
            self.task_tree.delete(item)

        tasks = self.service.get_all_tasks()

        for task in tasks:
            status = (
                "Выполнено"
                if task.is_completed
                else "Не выполнено"
            )

            self.task_tree.insert(
                "",
                "end",
                values=(
                    task.id,
                    task.title,
                    task.date,
                    status
                )
            )

    def get_form_data(self):
        """Получает данные из полей формы."""

        return (
            self.title_entry.get(),
            self.description_entry.get(),
            self.date_entry.get()
        )

    def clear_form(self):
        """Очищает поля ввода."""

        self.title_entry.delete(0, tk.END)
        self.description_entry.delete(0, tk.END)
        self.date_entry.delete(0, tk.END)

        self.selected_task_id = None

    def add_task(self):
        """Обрабатывает добавление задачи."""

        title, description, date = self.get_form_data()

        try:
            self.service.add_task(title, description, date)
            self.refresh_tasks()
            self.clear_form()

            messagebox.showinfo(
                "Успешно",
                "Задача добавлена."
            )

        except ValueError as error:
            messagebox.showerror("Ошибка", str(error))

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось добавить задачу: {error}"
            )

    def select_task(self, event=None):
        """Загружает выбранную задачу в поля формы."""

        selection = self.task_tree.selection()

        if not selection:
            return

        values = self.task_tree.item(
            selection[0],
            "values"
        )

        self.selected_task_id = int(values[0])

        task = next(
            (
                item for item in self.service.get_all_tasks()
                if item.id == self.selected_task_id
            ),
            None
        )

        if task is None:
            return

        self.title_entry.delete(0, tk.END)
        self.title_entry.insert(0, task.title)

        self.description_entry.delete(0, tk.END)
        self.description_entry.insert(0, task.description)

        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, task.date)

    def edit_task(self):
        """Обрабатывает редактирование задачи."""

        if self.selected_task_id is None:
            messagebox.showwarning(
                "Внимание",
                "Сначала выберите задачу из списка."
            )
            return

        title, description, date = self.get_form_data()

        try:
            task = next(
                item for item in self.service.get_all_tasks()
                if item.id == self.selected_task_id
            )

            self.service.edit_task(
                self.selected_task_id,
                title,
                description,
                date,
                task.is_completed
            )

            self.refresh_tasks()
            self.clear_form()

            messagebox.showinfo(
                "Успешно",
                "Задача изменена."
            )

        except ValueError as error:
            messagebox.showerror("Ошибка", str(error))

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось изменить задачу: {error}"
            )

    def delete_task(self):
        """Обрабатывает удаление выбранной задачи."""

        if self.selected_task_id is None:
            messagebox.showwarning(
                "Внимание",
                "Выберите задачу для удаления."
            )
            return

        answer = messagebox.askyesno(
            "Подтверждение",
            "Удалить выбранную задачу?"
        )

        if answer:
            try:
                self.service.delete_task(
                    self.selected_task_id
                )

                self.refresh_tasks()
                self.clear_form()

            except Exception as error:
                messagebox.showerror(
                    "Ошибка",
                    f"Не удалось удалить задачу: {error}"
                )

    def toggle_status(self):
        """Переключает статус выполнения задачи."""

        if self.selected_task_id is None:
            messagebox.showwarning(
                "Внимание",
                "Выберите задачу из списка."
            )
            return

        try:
            task = next(
                item for item in self.service.get_all_tasks()
                if item.id == self.selected_task_id
            )

            new_status = 0 if task.is_completed else 1

            self.service.change_status(
                self.selected_task_id,
                new_status
            )

            self.refresh_tasks()

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось изменить статус: {error}"
            )

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
