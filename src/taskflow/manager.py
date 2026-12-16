from typing import List, Optional
from .models import Task, Priority, TaskStatus
from .validator import validate_task_data

class TaskManager:
    def __init__(self) -> None:
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(
        self,
        title: str,
        priority: int = Priority.MEDIUM,
        tags: Optional[List[str]] = None
    ) -> Task:
        is_valid, message = validate_task_data(title, int(priority), tags)
        if not is_valid:
            raise ValueError(message)

        task = Task(
            id=self._next_id,
            title=title.strip(),
            priority=Priority(int(priority)),
            status=TaskStatus.NEW,
            is_done=False
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def complete_task(self, task_id: int) -> bool:
        for task in self._tasks:
            if task.id == task_id:
                task.is_done = True
                task.status = TaskStatus.DONE
                return True
        return False

    def delete_task(self, task_id: int) -> bool:
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def get_all_tasks(self) -> List[Task]:
        return list(self._tasks)

    def get_by_priority(self, priority: int) -> List[Task]:
        return [t for t in self._tasks if int(t.priority) == int(priority)]
