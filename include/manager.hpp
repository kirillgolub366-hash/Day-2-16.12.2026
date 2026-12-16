#pragma once
#include <vector>
#include <string>
#include <memory>
#include "models.hpp"
#include "logger.hpp"
#include "contracts.hpp"

namespace taskflow {

    class TaskManager {
    private:
        std::vector<Task> tasks_;
        int next_id_ = 1;
        Logger logger_;
        std::unique_ptr<IStorage> storage_;
        void sync();

    public:
        explicit TaskManager(
            std::unique_ptr<IStorage> storage = nullptr,
            const std::string& log_path = "logs/taskflow.log"
        );
        Task add_task(const std::string& title, Priority priority = Priority::MEDIUM, const std::vector<std::string>& tags = {});
        Task complete_task(int task_id);
        void delete_task(int task_id);
        std::vector<Task> get_all_tasks() const;
        std::vector<Task> get_by_priority(Priority priority) const;
    };

}
