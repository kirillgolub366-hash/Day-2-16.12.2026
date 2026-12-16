#include "../include/manager.hpp"
#include "../include/validator.hpp"
#include "../include/exceptions.hpp"
#include <algorithm>

namespace taskflow {

    TaskManager::TaskManager(std::unique_ptr<IStorage> storage, EventBus& bus, bool auto_save)
        : storage_(std::move(storage)), bus_(bus), auto_save_(auto_save) {
        if (storage_) {
            int max_id = 0;
            for (const auto& t : storage_->load_all()) {
                tasks_[t.id] = t;
                if (t.id > max_id) max_id = t.id;
            }
            next_id_ = max_id + 1;
        }
    }

    void TaskManager::autosave() {
        if (!storage_) return;
        if (auto_save_) {
            storage_->save_all(get_all_tasks());
            dirty_ = false;
        } else {
            dirty_ = true;
        }
    }

    void TaskManager::flush() {
        if (storage_ && dirty_) {
            storage_->save_all(get_all_tasks());
            dirty_ = false;
        }
    }

    Task TaskManager::add_task(const std::string& title, Priority priority, const std::vector<std::string>& tags) {
        std::string clean_title = validate_task_data(title, static_cast<int>(priority), tags);
        Task task{next_id_++, clean_title, priority, TaskStatus::NEW, false};
        tasks_[task.id] = task;
        autosave();
        bus_.emit("task_added", task);
        return task;
    }

    Task TaskManager::complete_task(int task_id) {
        auto it = tasks_.find(task_id);
        if (it == tasks_.end()) {
            throw TaskNotFoundError("Задача #" + std::to_string(task_id) + " не найдена");
        }
        it->second.is_done = true;
        it->second.status = TaskStatus::DONE;
        autosave();
        bus_.emit("task_completed", it->second);
        return it->second;
    }

    Task TaskManager::delete_task(int task_id) {
        auto it = tasks_.find(task_id);
        if (it == tasks_.end()) {
            throw TaskNotFoundError("Задача #" + std::to_string(task_id) + " не найдена");
        }
        Task removed = it->second;
        tasks_.erase(it);
        autosave();
        bus_.emit("task_deleted", removed);
        return removed;
    }

    std::vector<Task> TaskManager::get_all_tasks() const {
        std::vector<Task> result;
        result.reserve(tasks_.size());
        for (const auto& [id, task] : tasks_) {
            result.push_back(task);
        }
        std::sort(result.begin(), result.end(), [](const Task& a, const Task& b) {
            return a.id < b.id;
        });
        return result;
    }

    std::vector<Task> TaskManager::get_by_priority(Priority priority) const {
        std::vector<Task> result;
        for (const auto& [id, task] : tasks_) {
            if (task.priority == priority) {
                result.push_back(task);
            }
        }
        return result;
    }

}
