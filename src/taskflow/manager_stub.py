from typing import List, Optional
from .models import Task, Priority
from .contracts import IStorage, ITaskManager


class StubTaskManager(ITaskManager):
    def __init__(self, storage: Optional[IStorage] = None) -> None:
        self._storage = storage

    def add_task(self, title: str, priority: Priority = Priority.MEDIUM) -> Task:
        return Task(id=1, title=title, priority=priority)

    def get_all(self) -> List[Task]:
        return [Task(id=1, title="Тестовая заглушка задачи", priority=Priority.HIGH)]

    def complete_task(self, task_id: int) -> bool:
        return True

    def delete_task(self, task_id: int) -> bool:
        return True


if __name__ == "__main__":
    mgr = StubTaskManager()
    sample = mgr.add_task("Проверить контракты", Priority.HIGH)
    print("Заглушка работает:", sample)
