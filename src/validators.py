from datetime import datetime


def validate_task_data(title: str, date: str) -> None:
    """
    Проверяет обязательное название и необязательную дату задачи.

    Название и дата должны быть строками. Дата, если указана,
    должна соответствовать формату ДД.ММ.ГГГГ и существовать в календаре.
    """
    if not isinstance(title, str):
        raise ValueError("Название задачи должно быть текстом.")

    if not title.strip():
        raise ValueError("Название задачи не может быть пустым.")

    if not isinstance(date, str):
        raise ValueError("Дата задачи должна быть текстом.")

    if date.strip():
        try:
            datetime.strptime(date.strip(), "%d.%m.%Y")
        except ValueError:
            raise ValueError(
                "Неверная дата. Используйте существующую дату в формате ДД.ММ.ГГГГ."
            ) from None
