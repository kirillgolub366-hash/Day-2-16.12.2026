from typing import List, Optional
from .models import Task, Priority, TaskStatus
from .validator import validate_task_data
from .exceptions import TaskNotFoundError
from .contracts import IStorage
from .events import EventBus

class TaskManager:
    def __init__(
        self,
        storage: Optional[IStorage] = None,
        bus: Optional[EventBus] = None
    ) -> None:
        self._storage = storage
        self._bus = bus or EventBus()
        self._tasks: List[Task] = self._storage.load_all() if self._storage else []
        max_id = max((t.id for t in self._tasks), default=0)
        self._next_id: int = max_id + 1

    def _autosave(self) -> None:
        if self._storage:
            self._storage.save_all(self._tasks)

    def add_task(
        self,
        title: str,
        priority: int = Priority.MEDIUM,
        tags: Optional[List[str]] = None
    ) -> Task:
        clean_title = validate_task_data(title, int(priority), tags)
        task = Task(
            id=self._next_id,
            title=clean_title,
            priority=Priority(int(priority)),
            status=TaskStatus.NEW,
            is_done=False
        )
        self._tasks.append(task)
        self._next_id += 1
        self._autosave()
        self._bus.emit("task_added", task)
        return task

    def complete_task(self, task_id: int) -> Task:
        for task in self._tasks:
            if task.id == task_id:
                task.is_done = True
                task.status = TaskStatus.DONE
                self._autosave()
                self._bus.emit("task_completed", task)
                return task
        raise TaskNotFoundError(f"Задача #{task_id} не найдена")

    def delete_task(self, task_id: int) -> Task:
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                removed = self._tasks.pop(i)
                self._autosave()
                self._bus.emit("task_deleted", removed)
                return removed
        raise TaskNotFoundError(f"Задача #{task_id} не найдена")

    def get_all_tasks(self) -> List[Task]:
        return list(self._tasks)

    def get_by_priority(self, priority: int) -> List[Task]:
        return [t for t in self._tasks if int(t.priority) == int(priority)]
