"""Публичные протоколы (контракты) слоёв хранения и бизнес-логики TaskFlow."""

from typing import List, Optional, Protocol
from .models import Priority, Task


class IStorage(Protocol):
    """Абстрактный контракт постоянного хранилища задач."""

    def save_all(self, tasks: List[Task]) -> bool:
        """Сохранить полный список задач на внешний носитель."""
        ...

    def load_all(self) -> List[Task]:
        """Загрузить и восстановить список всех сохранённых задач."""
        ...

    def find_by_id(self, task_id: int) -> Optional[Task]:
        """Найти задачу по уникальному идентификатору или вернуть None."""
        ...


class ITaskManager(Protocol):
    """Абстрактный контракт менеджера управления задачами."""

    def add_task(
        self,
        title: str,
        priority: Priority = Priority.MEDIUM,
        tags: Optional[List[str]] = None,
    ) -> Task:
        """Создать и сохранить новую задачу после валидации входных данных."""
        ...

    def get_all_tasks(self) -> List[Task]:
        """Вернуть актуальный список всех задач."""
        ...

    def complete_task(self, task_id: int) -> Task:
        """Отметить задачу с указанным ID как выполненную."""
        ...

    def delete_task(self, task_id: int) -> Task:
        """Удалить задачу по её ID и вернуть удалённый объект."""
        ...
