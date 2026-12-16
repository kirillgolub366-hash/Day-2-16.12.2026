from taskflow.manager import TaskManager
from taskflow.models import Priority

def main() -> None:
    mgr = TaskManager()

    t1 = mgr.add_task("Изучить изоляцию логики", Priority.HIGH, ["day3", "python"])
    t2 = mgr.add_task("Написать валидатор", Priority.CRITICAL)
    print("Добавлены задачи:", mgr.get_all_tasks())

    try:
        mgr.add_task("О", 10)
    except ValueError as err:
        print("Валидатор отклонил некорректные данные:", err)

    mgr.complete_task(t1.id)
    print("Высокий приоритет:", mgr.get_by_priority(Priority.HIGH))

    mgr.delete_task(t2.id)
    print("Итоговый список после удаления:", mgr.get_all_tasks())

if __name__ == "__main__":
    main()
