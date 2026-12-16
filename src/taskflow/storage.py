import json
from dataclasses import asdict
from pathlib import Path
from typing import List, Optional
from .models import Task, Priority, TaskStatus
from .exceptions import StorageError

class JsonStorage:
    def __init__(self, filepath: str = "data/tasks.json") -> None:
        self.path = Path(filepath)

    def save_all(self, tasks: List[Task]) -> bool:
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            data = [asdict(t) for t in tasks]
            self.path.write_text(
                json.dumps(data, ensure_ascii=False, indent=2),
                encoding="utf-8"
            )
            return True
        except OSError as err:
            raise StorageError(f"Ошибка записи файла: {err}") from err

    def load_all(self) -> List[Task]:
        if not self.path.exists():
            return []
        try:
            raw_text = self.path.read_text(encoding="utf-8")
            data = json.loads(raw_text)
            if not isinstance(data, list):
                raise StorageError("Некорректная структура JSON-файла")
            tasks: List[Task] = []
            for item in data:
                tasks.append(
                    Task(
                        id=int(item["id"]),
                        title=str(item["title"]),
                        priority=Priority(int(item["priority"])),
                        status=TaskStatus(item.get("status", "new")),
                        is_done=bool(item.get("is_done", False)),
                    )
                )
            return tasks
        except (OSError, json.JSONDecodeError, KeyError, ValueError, TypeError) as err:
            raise StorageError(f"Файл данных повреждён или нечитаем: {err}") from err

    def find_by_id(self, task_id: int) -> Optional[Task]:
        for task in self.load_all():
            if task.id == task_id:
                return task
        return None
