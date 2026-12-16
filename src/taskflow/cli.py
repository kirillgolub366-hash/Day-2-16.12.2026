from .manager import TaskManager
from .models import Priority, Task
from .exceptions import TaskFlowError

class CLIController:
    def __init__(self, manager: TaskManager) -> None:
        self._mgr = manager

    @staticmethod
    def _print_table(tasks: list[Task]) -> None:
        if not tasks:
            print("Список задач пуст.")
            return
        print(f"{'ID':<4} | {'Статус':<6} | {'Приоритет':<10} | Название")
        print("-" * 50)
        for t in tasks:
            mark = "[✓]" if t.is_done else "[ ]"
            prio_name = Priority(int(t.priority)).name
            print(f"{t.id:<4} | {mark:<6} | {prio_name:<10} | {t.title}")

    def run(self) -> None:
        print("=== TaskFlow CLI (День 6: DI + EventBus) ===")
        print("Команды: add <название> | <1..4>, list, done <id>, del <id>, stats, filter <1..4>, exit")

        while True:
            try:
                raw = input("\ntaskflow> ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nВыход из программы.")
                break

            if not raw:
                continue

            parts = raw.split(maxsplit=1)
            cmd = parts[0].lower()
            arg = parts[1].strip() if len(parts) > 1 else ""

            try:
                if cmd == "exit":
                    print("Работа завершена.")
                    break
                elif cmd == "add":
                    if "|" in arg:
                        title_part, prio_part = [p.strip() for p in arg.split("|", 1)]
                        prio = int(prio_part)
                    else:
                        title_part, prio = arg, int(Priority.MEDIUM)
                    task = self._mgr.add_task(title_part, prio)
                    print(f"[OK] Добавлена задача #{task.id}: '{task.title}'")
                elif cmd == "list":
                    self._print_table(self._mgr.get_all_tasks())
                elif cmd == "done":
                    task = self._mgr.complete_task(int(arg))
                    print(f"[OK] Задача #{task.id} отмечена выполненной")
                elif cmd == "del":
                    removed = self._mgr.delete_task(int(arg))
                    print(f"[OK] Удалена задача #{removed.id}")
                elif cmd == "stats":
                    tasks = self._mgr.get_all_tasks()
                    total = len(tasks)
                    done = sum(1 for t in tasks if t.is_done)
                    print(f"Статистика: всего = {total}, выполнено = {done}, осталось = {total - done}")
                elif cmd == "filter":
                    prio = int(arg)
                    self._print_table(self._mgr.get_by_priority(prio))
                else:
                    print("Неизвестная команда. Доступно: add, list, done, del, stats, filter, exit")
            except ValueError:
                print("[Ошибка ввода] Проверьте числовой аргумент (ID или приоритет от 1 до 4).")
            except TaskFlowError as err:
                print(f"[Ошибка приложения] {err}")
