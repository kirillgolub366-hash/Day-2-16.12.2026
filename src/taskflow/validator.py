from typing import List, Optional
from .exceptions import ValidationError

def validate_task_data(
    title: str,
    priority: int,
    tags: Optional[List[str]] = None
) -> str:
    clean_title = title.strip()
    if len(clean_title) < 3:
        raise ValidationError("Название задачи должно содержать минимум 3 символа")
    if priority not in (1, 2, 3, 4):
        raise ValidationError("Приоритет должен быть числом от 1 до 4")
    if tags is not None:
        for tag in tags:
            if not isinstance(tag, str) or not tag.strip() or " " in tag.strip():
                raise ValidationError("Теги должны быть непустыми строками без пробелов")
    return clean_title
