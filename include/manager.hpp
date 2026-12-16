#pragma once
#include <vector>
#include <string>
#include <memory>
#include <unordered_map>
#include "models.hpp"
#include "contracts.hpp"
#include "events.hpp"

namespace taskflow {

    class TaskManager {
    private:
        std::unordered_map<int, Task> tasks_;
        int next_id_ = 1;
        std::unique_ptr<IStorage> storage_;
        EventBus& bus_;
        bool auto_save_ = true;
        bool dirty_ = false;
        void autosave();

    public:
        TaskManager(std::unique_ptr<IStorage> storage, EventBus& bus, bool auto_save = true);
        void flush();
        Task add_task(const std::string& title, Priority priority = Priority::MEDIUM, const std::vector<std::string>& tags = {});
        Task complete_task(int task_id);
        Task delete_task(int task_id);
        std::vector<Task> get_all_tasks() const;
        std::vector<Task> get_by_priority(Priority priority) const;
    };

}
