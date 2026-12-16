import sys
from pathlib import Path
from typing import List, Optional
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from taskflow.manager import TaskManager
from taskflow.models import Task, Priority, TaskStatus
from taskflow.events import EventBus
from taskflow.exceptions import ValidationError, TaskNotFoundError, StorageError


class FakeStorage:
    def __init__(self, simulate_io_error: bool = False) -> None:
        self.data: List[Task] = []
        self.simulate_io_error = simulate_io_error

    def load_all(self) -> List[Task]:
        return list(self.data)

    def save_all(self, tasks: List[Task]) -> bool:
        if self.simulate_io_error:
            raise StorageError("Имитация отказа диска при записи")
        self.data = list(tasks)
        return True

    def find_by_id(self, task_id: int) -> Optional[Task]:
        return next((t for t in self.data if t.id == task_id), None)


def test_add_task_success_and_event_emitted():
    # Arrange
    storage = FakeStorage()
    bus = EventBus()
    events = []
    bus.subscribe("task_added", lambda t: events.append(t.id))
    mgr = TaskManager(storage=storage, bus=bus)

    # Act
    task = mgr.add_task("Изучить AAA", Priority.HIGH)

    # Assert
    assert task.id == 1
    assert task.title == "Изучить AAA"
    assert len(storage.data) == 1
    assert events == [1]


def test_complete_task_changes_status():
    storage = FakeStorage()
    mgr = TaskManager(storage=storage)
    t = mgr.add_task("Завершить задачу", Priority.MEDIUM)

    done_task = mgr.complete_task(t.id)

    assert done_task.is_done is True
    assert done_task.status == TaskStatus.DONE


def test_delete_task_removes_from_storage():
    storage = FakeStorage()
    mgr = TaskManager(storage=storage)
    t1 = mgr.add_task("Первая задача", Priority.LOW)
    t2 = mgr.add_task("Вторая задача", Priority.HIGH)

    removed = mgr.delete_task(t1.id)

    assert removed.id == t1.id
    assert [t.id for t in mgr.get_all_tasks()] == [t2.id]


def test_get_by_priority_filters_correctly():
    mgr = TaskManager(storage=FakeStorage())
    mgr.add_task("Задача 1", Priority.LOW)
    mgr.add_task("Задача 2", Priority.CRITICAL)
    mgr.add_task("Задача 3", Priority.CRITICAL)

    critical = mgr.get_by_priority(Priority.CRITICAL)

    assert len(critical) == 2


@pytest.mark.parametrize("bad_id", [0, -5, 999])
def test_complete_nonexistent_task_raises(bad_id):
    mgr = TaskManager(storage=FakeStorage())
    with pytest.raises(TaskNotFoundError):
        mgr.complete_task(bad_id)


def test_delete_nonexistent_task_raises():
    mgr = TaskManager(storage=FakeStorage())
    with pytest.raises(TaskNotFoundError):
        mgr.delete_task(42)


def test_storage_io_error_propagates():
    storage = FakeStorage(simulate_io_error=False)
    mgr = TaskManager(storage=storage)
    storage.simulate_io_error = True

    with pytest.raises(StorageError):
        mgr.add_task("Ошибка записи", Priority.HIGH)
