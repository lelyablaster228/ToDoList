from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    """Модель задачи."""

    id: Optional[int]
    title: str
    description: str
    date: str
    is_completed: int
