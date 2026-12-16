#include "../include/manager.hpp"
#include "../include/validator.hpp"
#include <stdexcept>
#include <algorithm>

namespace taskflow {

    Task TaskManager::add_task(const std::string& title, Priority priority, const std::vector<std::string>& tags) {
        auto res = validate_task_data(title, static_cast<int>(priority), tags);
        if (!res.is_valid) {
            throw std::invalid_argument(res.message);
        }

        size_t first = title.find_first_not_of(" \t\n\r");
        size_t last = title.find_last_not_of(" \t\n\r");
        std::string clean_title = title.substr(first, last - first + 1);

        Task task{next_id_++, clean_title, priority, TaskStatus::NEW, false};
        tasks_.push_back(task);
        return task;
    }

    bool TaskManager::complete_task(int task_id) {
        for (auto& task : tasks_) {
            if (task.id == task_id) {
                task.is_done = true;
                task.status = TaskStatus::DONE;
                return true;
            }
        }
        return false;
    }

    bool TaskManager::delete_task(int task_id) {
        auto it = std::remove_if(tasks_.begin(), tasks_.end(), [task_id](const Task& t) {
            return t.id == task_id;
        });
        if (it != tasks_.end()) {
            tasks_.erase(it, tasks_.end());
            return true;
        }
        return false;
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
