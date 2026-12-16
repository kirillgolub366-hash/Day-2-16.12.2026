from taskflow.manager import TaskManager
from taskflow.models import Priority
from taskflow.exceptions import ValidationError, TaskNotFoundError, TaskFlowError

def main() -> None:
    mgr = TaskManager()

    t1 = mgr.add_task("Настроить логирование", Priority.HIGH)
    print("Успешно создана:", t1)

    # 1. Пустое имя задачи
    try:
        mgr.add_task("   ", Priority.MEDIUM)
    except ValidationError as err:
        print(f"[Перехвачено ValidationError] {err}")

    # 2. Отрицательный приоритет
    try:
        mgr.add_task("Тестовая задача", -5)
    except ValidationError as err:
        print(f"[Перехвачено ValidationError] {err}")

    # 3. Несуществующий ID
    try:
        mgr.delete_task(999)
    except TaskNotFoundError as err:
        print(f"[Перехвачено TaskNotFoundError] {err}")
    except TaskFlowError as err:
        print(f"[Перехвачено TaskFlowError] {err}")

    mgr.delete_task(t1.id)
    print("Программа завершилась штатно без аварийного падения.")

if __name__ == "__main__":
    main()
