from pathlib import Path
from taskflow.storage import JsonStorage
from taskflow.manager import TaskManager
from taskflow.models import Priority
from taskflow.exceptions import StorageError

def main() -> None:
    db_file = Path("data/tasks.json")
    if db_file.exists():
        db_file.unlink()

    # Сессия 1: создаём 3 задачи и сохраняем на диск
    storage1 = JsonStorage("data/tasks.json")
    mgr1 = TaskManager(storage=storage1)
    mgr1.add_task("Изучить JSON-сериализацию", Priority.HIGH)
    mgr1.add_task("Проверить кириллицу и экранирование", Priority.MEDIUM)
    t3 = mgr1.add_task("Синхронизировать счётчик ID", Priority.CRITICAL)
    mgr1.complete_task(t3.id)
    print("Сессия 1 сохранена (3 задачи).")

    # Сессия 2: имитируем перезапуск программы (новый менеджер читает файл с диска)
    storage2 = JsonStorage("data/tasks.json")
    mgr2 = TaskManager(storage=storage2)
    restored = mgr2.get_all_tasks()
    print(f"Сессия 2 восстановлена (задач: {len(restored)}):")
    for t in restored:
        print(" ", t)

    t4 = mgr2.add_task("Четвёртая задача после перезапуска", Priority.LOW)
    print(f"Новый ID после перезапуска: #{t4.id} (ожидался #4)")

    # Проверка обработки повреждённого файла
    broken_path = Path("data/broken.json")
    broken_path.write_text("{ broken_json: [1, 2 ", encoding="utf-8")
    try:
        JsonStorage("data/broken.json").load_all()
    except StorageError as err:
        print(f"[Перехвачено StorageError] {err}")
    finally:
        if broken_path.exists():
            broken_path.unlink()

if __name__ == "__main__":
    main()
