#include "../include/manager.hpp"
#include "../include/validator.hpp"
#include "../include/exceptions.hpp"
#include <algorithm>

namespace taskflow {

    TaskManager::TaskManager(std::unique_ptr<IStorage> storage, const std::string& log_path)
        : logger_(log_path), storage_(std::move(storage)) {
        if (storage_) {
            tasks_ = storage_->load_all();
            int max_id = 0;
            for (const auto& t : tasks_) {
                if (t.id > max_id) max_id = t.id;
            }
            next_id_ = max_id + 1;
        }
    }

    void TaskManager::sync() {
        if (storage_) {
            storage_->save_all(tasks_);
        }
    }

    Task TaskManager::add_task(const std::string& title, Priority priority, const std::vector<std::string>& tags) {
        std::string clean_title;
        try {
            clean_title = validate_task_data(title, static_cast<int>(priority), tags);
        } catch (const ValidationError& err) {
            logger_.warning("TaskManager", std::string("Ошибка валидации: ") + err.what());
            throw;
        }

        Task task{next_id_++, clean_title, priority, TaskStatus::NEW, false};
        tasks_.push_back(task);
        sync();
        logger_.info("TaskManager", "Создана задача #" + std::to_string(task.id));
        return task;
    }

    Task TaskManager::complete_task(int task_id) {
        for (auto& task : tasks_) {
            if (task.id == task_id) {
                task.is_done = true;
                task.status = TaskStatus::DONE;
                sync();
                logger_.info("TaskManager", "Выполнена задача #" + std::to_string(task_id));
                return task;
            }
        }
        logger_.warning("TaskManager", "Попытка завершить несуществующую задачу #" + std::to_string(task_id));
        throw TaskNotFoundError("Задача #" + std::to_string(task_id) + " не найдена");
    }

    void TaskManager::delete_task(int task_id) {
        auto it = std::remove_if(tasks_.begin(), tasks_.end(), [task_id](const Task& t) {
            return t.id == task_id;
        });
        if (it != tasks_.end()) {
            tasks_.erase(it, tasks_.end());
            sync();
            logger_.info("TaskManager", "Удалена задача #" + std::to_string(task_id));
            return;
        }
        logger_.warning("TaskManager", "Попытка удалить несуществующую задачу #" + std::to_string(task_id));
        throw TaskNotFoundError("Задача #" + std::to_string(task_id) + " не найдена");
    }

    std::vector<Task> TaskManager::get_all_tasks() const {
        return tasks_;
    }

    std::vector<Task> TaskManager::get_by_priority(Priority priority) const {
        std::vector<Task> result;
        for (const auto& task : tasks_) {
            if (task.priority == priority) {
                result.push_back(task);
            }
        }
        return result;
    }

}
