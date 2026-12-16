#pragma once
#include <vector>
#include <string>
#include "models.hpp"

namespace taskflow {

    class TaskManager {
    private:
        std::vector<Task> tasks_;
        int next_id_ = 1;

    public:
        Task add_task(const std::string& title, Priority priority = Priority::MEDIUM, const std::vector<std::string>& tags = {});
        bool complete_task(int task_id);
        bool delete_task(int task_id);
        std::vector<Task> get_all_tasks() const;
        std::vector<Task> get_by_priority(Priority priority) const;
    };

}
