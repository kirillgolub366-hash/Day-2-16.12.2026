"""Консольный контроллер с таблицей диспетчеризации команд и экспортом отчётов."""

from typing import Callable, Dict, List, Optional
from .analytics import AnalyticsService
from .exceptions import TaskFlowError
from .manager import TaskManager
from .models import Priority, Task


class CLIController:
    """Интерактивный обработчик пользовательских команд терминала."""

    def __init__(
        self,
        manager: TaskManager,
        analytics: Optional[AnalyticsService] = None,
    ) -> None:
        self._mgr = manager
        self._analytics = analytics or AnalyticsService()
        self._commands: Dict[str, Callable[[str], bool]] = {
            "add": self._cmd_add,
            "list": self._cmd_list,
            "done": self._cmd_done,
            "del": self._cmd_del,
            "stats": self._cmd_stats,
            "filter": self._cmd_filter,
            "report": self._cmd_report,
            "exit": self._cmd_exit,
        }

    @staticmethod
    def _print_table(tasks: List[Task]) -> None:
        if not tasks:
            print("Список задач пуст.")
            return
        print(f"{'ID':<4} | {'Статус':<6} | {'Приоритет':<10} | Название")
        print("-" * 50)
        for t in tasks:
            mark = "[✓]" if t.is_done else "[ ]"
            prio_name = Priority(int(t.priority)).name
            print(f"{t.id:<4} | {mark:<6} | {prio_name:<10} | {t.title}")

    def _cmd_add(self, arg: str) -> bool:
        if "|" in arg:
            title_part, prio_part = [p.strip() for p in arg.split("|", 1)]
            prio = int(prio_part)
        else:
            title_part, prio = arg, int(Priority.MEDIUM)
        task = self._mgr.add_task(title_part, prio)
        print(f"[OK] Добавлена задача #{task.id}: '{task.title}'")
        return True

    def _cmd_list(self, _arg: str) -> bool:
        self._print_table(self._mgr.get_all_tasks())
        return True

    def _cmd_done(self, arg: str) -> bool:
        task = self._mgr.complete_task(int(arg))
        print(f"[OK] Задача #{task.id} отмечена выполненной")
        return True

    def _cmd_del(self, arg: str) -> bool:
        removed = self._mgr.delete_task(int(arg))
        print(f"[OK] Удалена задача #{removed.id}")
        return True

    def _cmd_stats(self, _arg: str) -> bool:
        summary = self._analytics.build_summary(self._mgr.get_all_tasks())
        print(
            f"Статистика: всего = {summary['total']}, "
            f"выполнено = {summary['done']} ({summary['completion_rate']}%)"
        )
        return True

    def _cmd_filter(self, arg: str) -> bool:
        self._print_table(self._mgr.get_by_priority(int(arg)))
        return True

    def _cmd_report(self, arg: str) -> bool:
        tasks = self._mgr.get_all_tasks()
        print("\n" + self._analytics.to_markdown(tasks).strip())
        if arg:
            saved_path = self._analytics.export_markdown(tasks, arg)
            print(f"[OK] Отчёт экспортирован в файл: {saved_path}")
        return True

    def _cmd_exit(self, _arg: str) -> bool:
        print("Работа завершена.")
        return False

    def dispatch(self, raw_line: str) -> bool:
        """Разбирает строку ввода и вызывает соответствующий обработчик из таблицы."""
        parts = raw_line.strip().split(maxsplit=1)
        if not parts:
            return True
        cmd = parts[0].lower()
        arg = parts[1].strip() if len(parts) > 1 else ""
        handler = self._commands.get(cmd)
        if handler is None:
            print("Неизвестная команда. Доступно: add, list, done, del, stats, filter, report, exit")
            return True
        return handler(arg)

    def run(self) -> None:
        """Запускает главный цикл обработки команд."""
        print("=== TaskFlow CLI v1.0.0 ===")
        print("Команды: add <название> | <1..4>, list, done <id>, del <id>, stats, filter <1..4>, report [file.md], exit")
        while True:
            try:
                raw = input("\ntaskflow> ")
                if not self.dispatch(raw):
                    break
            except (EOFError, KeyboardInterrupt):
                print("\nВыход из программы.")
                break
            except ValueError:
                print("[Ошибка ввода] Проверьте числовой аргумент (ID или приоритет от 1 до 4).")
            except TaskFlowError as err:
                print(f"[Ошибка приложения] {err}")
