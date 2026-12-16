from typing import Dict, List, Optional
from .models import Task, Priority, TaskStatus
from .validator import validate_task_data
from .exceptions import TaskNotFoundError
from .contracts import IStorage
from .events import EventBus

class TaskManager:
    def __init__(
        self,
        storage: Optional[IStorage] = None,
        bus: Optional[EventBus] = None,
        auto_save: bool = True
    ) -> None:
        self._storage = storage
        self._bus = bus or EventBus()
        self._auto_save = auto_save
        self._dirty = False

        loaded = self._storage.load_all() if self._storage else []
        self._tasks: Dict[int, Task] = {t.id: t for t in loaded}
        self._next_id: int = max(self._tasks.keys(), default=0) + 1

    def _autosave(self) -> None:
        if not self._storage:
            return
        if self._auto_save:
            self._storage.save_all(self.get_all_tasks())
            self._dirty = False
        else:
            self._dirty = True

    def flush(self) -> None:
        if self._storage and self._dirty:
            self._storage.save_all(self.get_all_tasks())
            self._dirty = False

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
        self._tasks[task.id] = task
        self._next_id += 1
        self._autosave()
        self._bus.emit("task_added", task)
        return task

    def complete_task(self, task_id: int) -> Task:
        task = self._tasks.get(task_id)
        if task is None:
            raise TaskNotFoundError(f"Задача #{task_id} не найдена")
        task.is_done = True
        task.status = TaskStatus.DONE
        self._autosave()
        self._bus.emit("task_completed", task)
        return task

    def delete_task(self, task_id: int) -> Task:
        removed = self._tasks.pop(task_id, None)
        if removed is None:
            raise TaskNotFoundError(f"Задача #{task_id} не найдена")
        self._autosave()
        self._bus.emit("task_deleted", removed)
        return removed

    def get_all_tasks(self) -> List[Task]:
        return list(self._tasks.values())

    def get_by_priority(self, priority: int) -> List[Task]:
        target = int(priority)
        return [t for t in self._tasks.values() if int(t.priority) == target]
