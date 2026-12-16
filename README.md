# TaskFlow v1.0.0

Модульный кросс-языковой трекер задач (**Python 3.10+** и **C++17**), разработанный в рамках учебной практики с соблюдением принципов **SOLID** (SRP, DIP, OCP), паттерна **Command Dispatch Table** и индексацией данных за $O(1)$.

## Архитектура модулей
- `models` (`src/taskflow/models.py`, `include/models.hpp`) — сущности `Task`, `Priority`, `TaskStatus`.
- `contracts` (`src/taskflow/contracts.py`, `include/contracts.hpp`) — интерфейсы `IStorage`, `ITaskManager`.
- `validator` (`src/taskflow/validator.py`, `src/validator.cpp`) — проверка корректности входных данных.
- `exceptions` & `logger` — иерархия исключений (`TaskFlowError`) и файловое логирование (`logs/taskflow.log`).
- `storage` (`src/taskflow/storage.py`, `src/storage.cpp`) — постоянное хранение в JSON (Python) и CSV (C++).
- `events` (`src/taskflow/events.py`, `src/events.cpp`) — шина событий `EventBus` (паттерн Observer).
- `manager` (`src/taskflow/manager.py`, `src/manager.cpp`) — ядро бизнес-логики на хеш-таблице ($O(1)$) с отложенной записью `flush()`.
- `analytics` (`src/taskflow/analytics.py`, `src/analytics.cpp`) — расчёт статистики и экспорт отчётов в Markdown (принцип OCP).
- `cli` (`src/taskflow/cli.py`, `src/cli.cpp`) — интерактивный интерфейс командной строки.

## Запуск и команды CLI (Python)
```bash
python src/main.py
```
Доступные команды: `add <название> | <1..4>`, `list`, `done <id>`, `del <id>`, `stats`, `filter <1..4>`, `report [filename.md]`, `exit`.

## Сборка C++ (CMake)
```bash
cmake -B build && cmake --build build
```

## Результаты бенчмарков (20 000 задач + 10 000 обновлений)

| Реализация | Структура данных | Время выполнения | Ускорение |
| :--- | :--- | :---: | :---: |
| До оптимизации (Python) | `list` $O(N)$ + запись на каждый шаг | 396.8561 сек | 1.0x |
| После оптимизации (Python) | `dict` $O(1)$ + пакетная запись `flush()` | **0.4866 сек** | **815.6x** |
