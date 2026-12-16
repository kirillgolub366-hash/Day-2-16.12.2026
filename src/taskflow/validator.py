from typing import List, Optional, Tuple

def validate_task_data(
    title: str,
    priority: int,
    tags: Optional[List[str]] = None
) -> Tuple[bool, str]:
    clean_title = title.strip()
    if len(clean_title) < 3:
        return False, "Название задачи должно содержать минимум 3 символа"
    if priority not in (1, 2, 3, 4):
        return False, "Приоритет должен быть числом от 1 до 4"
    if tags is not None:
        for tag in tags:
            if not isinstance(tag, str) or not tag.strip() or " " in tag.strip():
                return False, "Теги должны быть непустыми строками без пробелов"
    return True, "OK"
