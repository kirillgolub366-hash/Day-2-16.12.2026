import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from taskflow.storage import JsonStorage
from taskflow.manager import TaskManager
from taskflow.models import Priority
from taskflow.exceptions import StorageError


def test_full_persistence_cycle_with_tmp_path(tmp_path):
    # Arrange
    db_file = tmp_path / "tasks.json"
    mgr1 = TaskManager(storage=JsonStorage(str(db_file)))
    t1 = mgr1.add_task("Интеграционный тест 1", Priority.HIGH)
    mgr1.add_task("Интеграционный тест 2", Priority.LOW)
    mgr1.complete_task(t1.id)

    # Act: имитация перезапуска приложения
    mgr2 = TaskManager(storage=JsonStorage(str(db_file)))
    restored = mgr2.get_all_tasks()
    t3 = mgr2.add_task("Новая задача после перезапуска", Priority.MEDIUM)

    # Assert
    assert len(restored) == 2
    assert restored[0].is_done is True
    assert t3.id == 3


def test_load_from_missing_file_returns_empty(tmp_path):
    storage = JsonStorage(str(tmp_path / "missing.json"))
    assert storage.load_all() == []


def test_load_corrupted_json_raises_storage_error(tmp_path):
    broken = tmp_path / "broken.json"
    broken.write_text("{ invalid_json: [1, 2 ", encoding="utf-8")
    storage = JsonStorage(str(broken))

    with pytest.raises(StorageError):
        storage.load_all()
