#pragma once
#include <optional>
#include <string>
#include <vector>
#include "models.hpp"

namespace taskflow {

    /**
     * @brief Абстрактный интерфейс постоянного хранилища задач.
     */
    class IStorage {
    public:
        virtual ~IStorage() = default;

        /**
         * @brief Сохраняет переданный список задач в хранилище.
         * @param tasks Вектор задач для сериализации.
         * @return true при успешной записи.
         */
        virtual bool save_all(const std::vector<Task>& tasks) = 0;

        /**
         * @brief Загружает все задачи из хранилища.
         * @return Вектор восстановленных задач.
         */
        virtual std::vector<Task> load_all() = 0;

        /**
         * @brief Выполняет поиск задачи по идентификатору.
         * @param task_id Уникальный ID задачи.
         * @return Найденная задача или std::nullopt.
         */
        virtual std::optional<Task> find_by_id(int task_id) const = 0;
    };

    /**
     * @brief Абстрактный интерфейс ядра управления задачами.
     */
    class ITaskManager {
    public:
        virtual ~ITaskManager() = default;

        /**
         * @brief Создаёт новую задачу после проверки корректности полей.
         */
        virtual Task add_task(const std::string& title, Priority priority = Priority::MEDIUM) = 0;

        /**
         * @brief Возвращает список всех задач.
         */
        virtual std::vector<Task> get_all_tasks() const = 0;

        /**
         * @brief Переводит задачу в статус DONE.
         */
        virtual Task complete_task(int task_id) = 0;

        /**
         * @brief Удаляет задачу по идентификатору.
         */
        virtual Task delete_task(int task_id) = 0;
    };

}
