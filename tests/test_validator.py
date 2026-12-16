import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from taskflow.validator import validate_task_data
from taskflow.exceptions import ValidationError


def test_validate_valid_title_strips_spaces():
    # Arrange & Act
    result = validate_task_data("  Подготовить тесты  ", 2, ["day7", "pytest"])
    # Assert
    assert result == "Подготовить тесты"


@pytest.mark.parametrize("bad_title", ["", "   ", "ab", "  x  "])
def test_validate_short_or_empty_title_raises(bad_title):
    with pytest.raises(ValidationError):
        validate_task_data(bad_title, 2)


@pytest.mark.parametrize("bad_priority", [0, -1, 5, 100])
def test_validate_invalid_priority_raises(bad_priority):
    with pytest.raises(ValidationError):
        validate_task_data("Нормальный заголовок", bad_priority)


def test_validate_invalid_tags_raises():
    with pytest.raises(ValidationError):
        validate_task_data("Задача с тегом", 3, ["valid", "bad tag"])
