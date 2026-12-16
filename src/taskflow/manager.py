from typing import List, Optional
from .models import Task, Priority, TaskStatus
from .validator import validate_task_data
from .exceptions import TaskNotFoundError, ValidationError
from .logger import Logger
from .contracts import IStorage

class TaskManager:
    def __init__(
        self,
        storage: Optional[IStorage] = None,
        logger: Optional[Logger] = None
    ) -> None:
        self._storage = storage
        self._logger = logger or Logger()
        self._tasks: List[Task] = self._storage.load_all() if self._storage else []
        max_id = max((t.id for t in self._tasks), default=0)
        self._next_id: int = max_id + 1

    def _sync(self) -> None:
        if self._storage:
            self._storage.save_all(self._tasks)

    def add_task(
        self,
        title: str,
        priority: int = Priority.MEDIUM,
        tags: Optional[List[str]] = None
    ) -> Task:
        try:
            clean_title = validate_task_data(title, int(priority), tags)
        except ValidationError as err:
            self._logger.warning("TaskManager", f"Ошибка валидации при добавлении: {err}")
            raise

        task = Task(
            id=self._next_id,
            title=clean_title,
            priority=Priority(int(priority)),
            status=TaskStatus.NEW,
            is_done=False
        )
        self._tasks.append(task)
        self._next_id += 1
        self._sync()
        self._logger.info("TaskManager", f"Создана задача #{task.id}: '{task.title}'")
        return task

    def complete_task(self, task_id: int) -> Task:
        for task in self._tasks:
            if task.id == task_id:
                task.is_done = True
                task.status = TaskStatus.DONE
                self._sync()
                self._logger.info("TaskManager", f"Задача #{task_id} отмечена выполненной")
                return task
        self._logger.warning("TaskManager", f"Попытка завершить несуществующую задачу #{task_id}")
        raise TaskNotFoundError(f"Задача #{task_id} не найдена")

    def delete_task(self, task_id: int) -> None:
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                self._sync()
                self._logger.info("TaskManager", f"Удалена задача #{task_id}")
                return
        self._logger.warning("TaskManager", f"Попытка удалить несуществующую задачу #{task_id}")
        raise TaskNotFoundError(f"Задача #{task_id} не найдена")

    def get_all_tasks(self) -> List[Task]:
        return list(self._tasks)

    def get_by_priority(self, priority: int) -> List[Task]:
        return [t for t in self._tasks if int(t.priority) == int(priority)]
