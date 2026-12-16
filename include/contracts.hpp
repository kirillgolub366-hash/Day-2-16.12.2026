#pragma once
#include <vector>
#include <optional>
#include <string>
#include "models.hpp"

namespace taskflow {

    class IStorage {
    public:
        virtual ~IStorage() = default;
        virtual bool save_all(const std::vector<Task>& tasks) = 0;
        virtual std::vector<Task> load_all() = 0;
        virtual std::optional<Task> find_by_id(int task_id) const = 0;
    };

    class ITaskManager {
    public:
        virtual ~ITaskManager() = default;
        virtual Task add_task(const std::string& title, Priority priority = Priority::MEDIUM) = 0;
        virtual std::vector<Task> get_all() const = 0;
        virtual bool complete_task(int task_id) = 0;
        virtual bool delete_task(int task_id) = 0;
    };

}
