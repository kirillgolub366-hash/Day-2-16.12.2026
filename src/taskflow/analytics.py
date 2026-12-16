"""Модуль аналитики и экспорта отчётов (принцип Open/Closed — без правки TaskManager)."""

from collections import Counter
from pathlib import Path
from typing import Any, Dict, List
from .models import Priority, Task


class AnalyticsService:
    """Сервис агрегации статистики по списку задач."""

    def build_summary(self, tasks: List[Task]) -> Dict[str, Any]:
        """Формирует сводку: всего задач, выполнено, процент, по приоритетам и топ-3 тега."""
        total = len(tasks)
        done = sum(1 for t in tasks if t.is_done)
        rate = round((done / total * 100), 1) if total > 0 else 0.0

        by_prio = Counter(int(t.priority) for t in tasks)
        prio_summary = {
            Priority(k).name: v for k, v in sorted(by_prio.items())
        }

        tag_counter: Counter[str] = Counter()
        for t in tasks:
            tags = getattr(t, "tags", None) or []
            tag_counter.update(tags)

        return {
            "total": total,
            "done": done,
            "completion_rate": rate,
            "by_priority": prio_summary,
            "top_tags": tag_counter.most_common(3),
        }

    def to_markdown(self, tasks: List[Task]) -> str:
        """Генерирует форматированный Markdown-отчёт по задачам."""
        summary = self.build_summary(tasks)
        lines = [
            "# Аналитический отчёт TaskFlow v1.0.0",
            "",
            f"- **Всего задач:** {summary['total']}",
            f"- **Выполнено:** {summary['done']} ({summary['completion_rate']}%)",
            "",
            "## Распределение по приоритетам",
        ]
        if summary["by_priority"]:
            for prio, count in summary["by_priority"].items():
                lines.append(f"- **{prio}:** {count}")
        else:
            lines.append("- Задачи отсутствуют")

        lines.extend(["", "## Топ-3 популярных тега"])
        if summary["top_tags"]:
            for tag, count in summary["top_tags"]:
                lines.append(f"- `#{tag}` — {count}")
        else:
            lines.append("- Теги не указаны")

        return "\n".join(lines) + "\n"

    def export_markdown(self, tasks: List[Task], filepath: str) -> Path:
        """Сохраняет Markdown-отчёт на диск."""
        out = Path(filepath)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(self.to_markdown(tasks), encoding="utf-8")
        return out
