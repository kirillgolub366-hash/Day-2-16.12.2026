# Changelog

## - 2026-12-16
### Added
- Модуль аналитики `AnalyticsService` (`src/taskflow/analytics.py`, `include/analytics.hpp`, `src/analytics.cpp`) с расчётом процента выполнения, статистики по приоритетам и топ-3 тегов.
- Команда `report [filename.md]` в CLI для вывода аналитики в консоль и экспорта в Markdown.
- Модульные тесты аналитики (`tests/test_analytics.py`) с проверкой пустого списка задач.
- Полная документация проекта в `README.md`.
