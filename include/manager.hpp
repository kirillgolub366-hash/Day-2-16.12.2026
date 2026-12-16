#pragma once
#include <vector>
#include <string>
#include "models.hpp"
#include "logger.hpp"

namespace taskflow {

    class TaskManager {
    private:
        std::vector<Task> tasks_;
        int next_id_ = 1;
        Logger logger_;

    public:
        explicit TaskManager(const std::string& log_path = "logs/taskflow.log") : logger_(log_path) {}
        Task add_task(const std::string& title, Priority priority = Priority::MEDIUM, const std::vector<std::string>& tags = {});
        Task complete_task(int task_id);
        void delete_task(int task_id);
        std::vector<Task> get_all_tasks() const;
        std::vector<Task> get_by_priority(Priority priority) const;
    };

}
