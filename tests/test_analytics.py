import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from taskflow.analytics import AnalyticsService
from taskflow.models import Priority, Task


def test_analytics_empty_list_no_zero_division():
    service = AnalyticsService()
    summary = service.build_summary([])
    assert summary["total"] == 0
    assert summary["done"] == 0
    assert summary["completion_rate"] == 0.0


def test_analytics_summary_and_markdown_export(tmp_path):
    service = AnalyticsService()
    tasks = [
        Task(id=1, title="Задача 1", priority=Priority.HIGH, is_done=True),
        Task(id=2, title="Задача 2", priority=Priority.HIGH, is_done=False),
        Task(id=3, title="Задача 3", priority=Priority.LOW, is_done=True),
    ]
    summary = service.build_summary(tasks)
    assert summary["total"] == 3
    assert summary["done"] == 2
    assert summary["completion_rate"] == 66.7
    assert summary["by_priority"] == {"LOW": 1, "HIGH": 2}

    report_path = tmp_path / "summary.md"
    service.export_markdown(tasks, str(report_path))
    content = report_path.read_text(encoding="utf-8")
    assert "66.7%" in content
