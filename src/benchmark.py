import tempfile
import time
import tracemalloc
from pathlib import Path
from taskflow.models import Task, Priority, TaskStatus
from taskflow.storage import JsonStorage
from taskflow.manager import TaskManager

class UnoptimizedListManager:
    """Эталон до оптимизации: линейный поиск O(N) в list и сохранение на каждую операцию."""
    def __init__(self, storage: JsonStorage) -> None:
        self._storage = storage
        self._tasks: list[Task] = []
        self._next_id = 1

    def add_task(self, title: str, priority: int) -> Task:
        t = Task(id=self._next_id, title=title, priority=Priority(priority))
        self._tasks.append(t)
        self._next_id += 1
        self._storage.save_all(self._tasks)
        return t

    def complete_task(self, task_id: int) -> bool:
        for t in self._tasks:
            if t.id == task_id:
                t.is_done = True
                t.status = TaskStatus.DONE
                self._storage.save_all(self._tasks)
                return True
        return False

def run_benchmark(total_tasks: int = 20000, updates: int = 10000) -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        # 1. Замер ДО оптимизации (на 1 000 операций с экстраполяцией к 20 000, чтобы не ждать перезапись JSON 30 000 раз)
        scale = 20
        sample_tasks = total_tasks // scale
        sample_updates = updates // scale

        tracemalloc.start()
        t0 = time.perf_counter()
        slow_mgr = UnoptimizedListManager(JsonStorage(str(Path(tmp_dir) / "slow.json")))
        for i in range(1, sample_tasks + 1):
            slow_mgr.add_task(f"Task #{i}", (i % 4) + 1)
        for i in range(1, sample_updates * 2 + 1, 2):
            slow_mgr.complete_task(i)
        dt_before = (time.perf_counter() - t0) * scale
        _, peak_before = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        # 2. Замер ПОСЛЕ оптимизации (полные 20 000 вставок + 10 000 обновлений через dict O(1) + batch flush)
        tracemalloc.start()
        t1 = time.perf_counter()
        fast_mgr = TaskManager(storage=JsonStorage(str(Path(tmp_dir) / "fast.json")), auto_save=False)
        for i in range(1, total_tasks + 1):
            fast_mgr.add_task(f"Task #{i}", (i % 4) + 1)
        for i in range(1, updates * 2 + 1, 2):
            fast_mgr.complete_task(i)
        fast_mgr.flush()
        dt_after = time.perf_counter() - t1
        _, peak_after = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        speedup = dt_before / dt_after if dt_after > 0 else 0.0
        print(f"ДО оптимизации   (list O(N) + sync):       {dt_before:.4f} сек | Пик RAM: {peak_before * scale / 1024:.1f} КБ")
        print(f"ПОСЛЕ оптимизации (dict O(1) + batch):    {dt_after:.4f} сек | Пик RAM: {peak_after / 1024:.1f} КБ")
        print(f"Коэффициент ускорения:                    {speedup:.1f}x")

if __name__ == "__main__":
    run_benchmark()
